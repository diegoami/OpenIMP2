// OpenIMP2 original tooling. Decompile a list of function entries into a private folder.
//
// Arguments: <file with one hex address per line> <output folder>
// Writes <output>/<address>.c for each function that exists at the address. The output is
// derived from the analysed program and must stay private; it is never committed.
//
// @category OpenIMP2
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileOptions;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.PrintWriter;

public class DecompileList extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        File list = new File(args[0]);
        File outDir = new File(args[1]);
        outDir.mkdirs();
        DecompInterface decompiler = new DecompInterface();
        decompiler.setOptions(new DecompileOptions());
        decompiler.toggleCCode(true);
        decompiler.toggleSyntaxTree(true);
        decompiler.setSimplificationStyle("decompile");
        if (!decompiler.openProgram(currentProgram)) {
            decompiler.dispose();
            throw new IllegalStateException("Decompiler could not open the program: " + decompiler.getLastMessage());
        }
        int written = 0, missing = 0, failed = 0;
        try (BufferedReader reader = new BufferedReader(new FileReader(list))) {
            String line;
            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) {
                    continue;
                }
                Address address = toAddr(line);
                Function function = getFunctionAt(address);
                if (function == null) {
                    missing++;
                    continue;
                }
                DecompileResults result = decompiler.decompileFunction(function, 60, monitor);
                if (result.getDecompiledFunction() == null) {
                    failed++;
                    continue;
                }
                try (PrintWriter writer = new PrintWriter(new File(outDir, line + ".c"), "UTF-8")) {
                    writer.println(result.getDecompiledFunction().getC());
                }
                written++;
            }
        } finally {
            decompiler.dispose();
        }
        println(String.format("DecompileList: written=%d missing=%d failed=%d", written, missing, failed));
    }
}
