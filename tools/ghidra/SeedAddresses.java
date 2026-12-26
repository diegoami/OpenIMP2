// OpenIMP2 original tooling. Define a function at each address of a list before the analysis runs.
//
// Arguments: <file with one hexadecimal virtual address per line>
// Blank lines and '#' comments are ignored. Every address that lies in executable memory and
// has no function yet is disassembled and made a function, so that the auto-analysis that
// follows works from it. Prints counts only.
//
// @category OpenIMP2
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.address.AddressSpace;
import ghidra.program.model.listing.Function;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;

import java.io.BufferedReader;
import java.io.FileReader;
import java.nio.charset.StandardCharsets;

public class SeedAddresses extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        if (args.length < 1 || args[0].isBlank()) {
            println("SeedAddresses: missing seed file argument");
            return;
        }
        Memory memory = currentProgram.getMemory();
        AddressSpace space = currentProgram.getAddressFactory().getDefaultAddressSpace();
        int total = 0, created = 0, existing = 0, skipped = 0, failed = 0;
        try (BufferedReader reader = new BufferedReader(new FileReader(args[0], StandardCharsets.UTF_8))) {
            String raw;
            while ((raw = reader.readLine()) != null) {
                int comment = raw.indexOf('#');
                String line = (comment >= 0 ? raw.substring(0, comment) : raw).trim();
                if (line.isEmpty()) {
                    continue;
                }
                if (line.startsWith("0x") || line.startsWith("0X")) {
                    line = line.substring(2);
                }
                total++;
                try {
                    Address address = space.getAddress(Long.parseUnsignedLong(line, 16));
                    MemoryBlock block = memory.getBlock(address);
                    if (block == null || !block.isExecute()) {
                        skipped++;
                        continue;
                    }
                    if (getFunctionAt(address) != null) {
                        existing++;
                        continue;
                    }
                    disassemble(address);
                    if (createFunction(address, null) != null) {
                        created++;
                    } else {
                        failed++;
                    }
                } catch (Exception exc) {
                    failed++;
                }
            }
        }
        println(String.format("SeedAddresses: total=%d created=%d existing=%d skipped=%d failed=%d",
                total, created, existing, skipped, failed));
    }
}
