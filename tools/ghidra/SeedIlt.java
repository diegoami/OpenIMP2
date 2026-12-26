// OpenIMP2 original tooling. Seed functions from an incremental-link jump table (ILT).
//
// MSVC incremental linking leaves a run of 5-byte "jmp rel32" stubs at the start of the
// first code section. Each stub targets one function entry. Default analysis does not
// define functions for every stub target, so this pre-script defines the stubs as thunks
// and creates a function at each distinct target before auto-analysis runs.
//
// Run with -preScript before analysis. Prints counts only.
//
// @category OpenIMP2
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;

public class SeedIlt extends GhidraScript {
    private static final int MAX_STUBS = 1 << 20;

    @Override
    public void run() throws Exception {
        Memory memory = currentProgram.getMemory();
        Address stub = null;
        for (MemoryBlock block : memory.getBlocks()) {
            if (block.isExecute()) {
                stub = block.getStart();
                break;
            }
        }
        if (stub == null) {
            println("SeedIlt: no executable block");
            return;
        }
        // Skip alignment padding before the table.
        while (stub.compareTo(memory.getMaxAddress()) < 0) {
            byte op = memory.getByte(stub);
            if (op == (byte) 0x90 || op == (byte) 0xCC) {
                stub = stub.add(1);
            } else {
                break;
            }
        }
        byte[] instruction = new byte[5];
        int count = 0, created = 0, thunks = 0, failed = 0;
        while (count < MAX_STUBS && memory.getBytes(stub, instruction) == 5 && instruction[0] == (byte) 0xE9) {
            long relative = (long) (instruction[1] & 0xFF) | (long) (instruction[2] & 0xFF) << 8
                | (long) (instruction[3] & 0xFF) << 16 | (long) (instruction[4] & 0xFF) << 24;
            if (relative >= 0x80000000L) {
                relative -= 0x100000000L;
            }
            Address target = stub.add(5 + relative);
            MemoryBlock block = memory.getBlock(target);
            if (block == null || !block.isExecute() || target.equals(stub)) {
                break;
            }
            count++;
            try {
                Function targetFunction = getFunctionAt(target);
                if (targetFunction == null) {
                    disassemble(target);
                    targetFunction = createFunction(target, null);
                    if (targetFunction != null) {
                        created++;
                    }
                }
                Function stubFunction = getFunctionAt(stub);
                if (stubFunction == null) {
                    disassemble(stub);
                    stubFunction = createFunction(stub, null);
                }
                if (stubFunction != null && targetFunction != null && !stubFunction.isThunk()) {
                    stubFunction.setThunkedFunction(targetFunction);
                }
                if (stubFunction != null && stubFunction.isThunk()) {
                    thunks++;
                }
            } catch (Exception exc) {
                failed++;
            }
            stub = stub.add(5);
        }
        println(String.format("SeedIlt: stubs=%d created=%d thunks=%d failed=%d table_bytes=%d",
            count, created, thunks, failed, count * 5L));
    }
}
