// OpenIMP2 original tooling. Measure decompiler success over discovered functions.
//
// Arguments: <output folder> [timeout seconds per function]
// Writes <output>/baseline_full.json (environment and counts) and
// <output>/functions.csv (address, size, block, flags, outcome, milliseconds per function).
// No function names, pseudocode or listings are written.
//
// @category OpenIMP2
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileOptions;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.framework.Application;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.mem.MemoryBlock;

import java.io.File;
import java.io.PrintWriter;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.TreeMap;

public class DecompBaseline extends GhidraScript {
    private static String json(String text) {
        StringBuilder out = new StringBuilder("\"");
        for (char c : text.toCharArray()) {
            if (c == '"' || c == '\\') {
                out.append('\\').append(c);
            } else if (c < 0x20) {
                out.append(String.format("\\u%04x", (int) c));
            } else {
                out.append(c);
            }
        }
        return out.append('"').toString();
    }

    private static String json(Map<String, ?> map) {
        StringBuilder out = new StringBuilder("{");
        for (Map.Entry<String, ?> entry : map.entrySet()) {
            if (out.length() > 1) {
                out.append(',');
            }
            Object value = entry.getValue();
            out.append(json(entry.getKey())).append(':');
            if (value instanceof Map) {
                out.append(json((Map<String, ?>) value));
            } else if (value instanceof String) {
                out.append(json((String) value));
            } else if (value instanceof Double) {
                out.append(String.format(java.util.Locale.ROOT, "%.3f", (Double) value));
            } else {
                out.append(value);
            }
        }
        return out.append('}').toString();
    }

    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        File outDir = new File(args.length > 0 ? args[0] : ".");
        int timeout = args.length > 1 ? Integer.parseInt(args[1]) : 30;
        outDir.mkdirs();
        long started = System.nanoTime();

        DecompInterface decompiler = new DecompInterface();
        decompiler.setOptions(new DecompileOptions());
        decompiler.toggleCCode(true);
        decompiler.toggleSyntaxTree(true);
        decompiler.setSimplificationStyle("decompile");
        if (!decompiler.openProgram(currentProgram)) {
            decompiler.dispose();
            throw new IllegalStateException("Decompiler could not open the program: " + decompiler.getLastMessage());
        }

        Map<String, Integer> kinds = new LinkedHashMap<>();
        for (String kind : new String[] {"internal", "import_thunk", "thunk", "external"}) {
            kinds.put(kind, 0);
        }
        Map<String, Integer> outcomes = new LinkedHashMap<>();
        for (String outcome : new String[] {"ok", "timeout", "error", "not_attempted"}) {
            outcomes.put(outcome, 0);
        }
        Map<String, Integer> byBlock = new TreeMap<>();
        Map<String, Integer> outcomeByBlock = new TreeMap<>();
        long eligibleBytes = 0, okBytes = 0, totalMillis = 0, largest = 0;

        try (PrintWriter rows = new PrintWriter(new File(outDir, "functions.csv"), "UTF-8")) {
            rows.println("address,size,block,execute,flags,outcome,ms");
            FunctionIterator functions = currentProgram.getFunctionManager().getFunctions(true);
            int total = 0;
            while (functions.hasNext() && !monitor.isCancelled()) {
                Function function = functions.next();
                total++;
                String kind = "internal";
                if (function.isExternal()) {
                    kind = "external";
                } else if (function.isThunk()) {
                    Function target = function.getThunkedFunction(true);
                    kind = target != null && target.isExternal() ? "import_thunk" : "thunk";
                }
                kinds.put(kind, kinds.get(kind) + 1);
                if (!kind.equals("internal")) {
                    continue;
                }
                MemoryBlock block = currentProgram.getMemory().getBlock(function.getEntryPoint());
                String blockName = block != null ? block.getName() : "(none)";
                boolean execute = block != null && block.isExecute();
                long size = function.getBody().getNumAddresses();
                String flags = (function.hasVarArgs() ? "v" : "") + (function.isInline() ? "i" : "")
                        + (function.hasCustomVariableStorage() ? "s" : "");
                eligibleBytes += size;
                largest = Math.max(largest, size);
                byBlock.put(blockName, byBlock.containsKey(blockName) ? byBlock.get(blockName) + 1 : 1);

                long begin = System.nanoTime();
                DecompileResults result = decompiler.decompileFunction(function, timeout, monitor);
                long millis = (System.nanoTime() - begin) / 1_000_000L;
                totalMillis += millis;
                String outcome, detail = "";
                // A successful decompilation reports an empty message, never null.
                String message = result == null ? null : result.getErrorMessage();
                boolean failed = message != null && !message.isEmpty();
                if (result == null) {
                    outcome = "not_attempted";
                } else if (result.isTimedOut()) {
                    outcome = "timeout";
                } else if (failed || !result.decompileCompleted() || result.getDecompiledFunction() == null) {
                    outcome = "error";
                    // Only the first line of the message, collapsed; it never contains pseudocode.
                    detail = String.valueOf(message).split("\\R", 2)[0].replaceAll("[\",\\s]+", " ").trim();
                } else {
                    outcome = "ok";
                    okBytes += size;
                }
                outcomes.put(outcome, outcomes.get(outcome) + 1);
                String key = blockName + ":" + outcome;
                outcomeByBlock.put(key, outcomeByBlock.containsKey(key) ? outcomeByBlock.get(key) + 1 : 1);
                rows.println(String.format("%s,%d,%s,%d,%s,%s,%d,%s", function.getEntryPoint(), size, blockName,
                    execute ? 1 : 0, flags, outcome, millis, detail));
            }
        } finally {
            decompiler.dispose();
        }

        Map<String, Object> report = new LinkedHashMap<>();
        report.put("schema", 1);
        report.put("tool", "DecompBaseline.java");
        Map<String, Object> ghidra = new LinkedHashMap<>();
        ghidra.put("version", Application.getApplicationVersion());
        ghidra.put("release", Application.getApplicationReleaseName());
        ghidra.put("java", System.getProperty("java.version"));
        report.put("ghidra", ghidra);
        Map<String, Object> program = new LinkedHashMap<>();
        program.put("name", currentProgram.getName());
        program.put("language", currentProgram.getLanguageID().getIdAsString());
        program.put("compiler_spec", currentProgram.getCompilerSpec().getCompilerSpecID().getIdAsString());
        program.put("image_base", "0x" + currentProgram.getImageBase());
        program.put("md5", currentProgram.getExecutableMD5());
        program.put("sha256", currentProgram.getExecutableSHA256());
        program.put("path", currentProgram.getExecutablePath());
        report.put("program", program);
        report.put("timeout_seconds", timeout);
        report.put("functions", kinds);
        report.put("outcomes", outcomes);
        report.put("internal_by_block", byBlock);
        report.put("outcomes_by_block", outcomeByBlock);
        Map<String, Object> bytes = new LinkedHashMap<>();
        bytes.put("eligible_body_bytes", eligibleBytes);
        bytes.put("ok_body_bytes", okBytes);
        bytes.put("largest_eligible_body", largest);
        report.put("bytes", bytes);
        report.put("decompile_seconds", totalMillis / 1000.0);
        report.put("elapsed_seconds", (System.nanoTime() - started) / 1_000_000_000.0);
        report.put("cancelled", monitor.isCancelled());
        try (PrintWriter writer = new PrintWriter(new File(outDir, "baseline_full.json"), "UTF-8")) {
            writer.println(json(report));
        }
        println("DecompBaseline: " + json(kinds) + " outcomes " + json(outcomes));
    }
}
