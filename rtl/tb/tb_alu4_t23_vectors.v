// =============================================================================
// rtl/tb/tb_alu4_t23_vectors.v
//
// Testbench 24 vector chuan T23 (sinh tu dong boi scripts/rtl_run_t23_vectors.py)
// de doi chieu truc tiep RTL (alu4_rtl.v) voi Pre-Layout & Post-Layout Ngspice.
// =============================================================================

`timescale 1ns / 1ps

module tb_alu4_t23_vectors;
    reg  [3:0] A, B;
    reg  [2:0] S;
    wire [3:0] Result;
    wire       Cout;

    alu4_rtl dut (.A(A), .B(B), .S(S), .Result(Result), .Cout(Cout));

    task run_vec;
        input [23:0] vid;
        input [2:0]  s_in;
        input [3:0]  a_in;
        input [3:0]  b_in;
        begin
            S = s_in; A = a_in; B = b_in;
            #1;
            $display("RTL_VEC|%s|%03b|%04b|%04b|%04b|%0b", vid, S, A, B, Result, Cout);
        end
    endtask

    initial begin
        run_vec("V00", 3'b000, 4'b0000, 4'b0000); // ADD: 0000 + 0000 = 0000, C=0
        run_vec("V01", 3'b000, 4'b0101, 4'b0011); // ADD: 0101 + 0011 = 1000 (5+3=8), C=0
        run_vec("V02", 3'b000, 4'b1111, 4'b0001); // ADD: 1111 + 0001 = 0000 (15+1=16), C=1 (carry lan 0->3)
        run_vec("V03", 3'b001, 4'b0111, 4'b0010); // SUB: 0111 - 0010 = 0101 (7-2=5, A>B), C=1
        run_vec("V04", 3'b001, 4'b1010, 4'b1010); // SUB: 1010 - 1010 = 0000 (10-10=0, A=B), C=1
        run_vec("V05", 3'b001, 4'b0000, 4'b0001); // SUB: 0000 - 0001 = 1111 (0-1=-1, borrow 4 bit), C=0
        run_vec("V06", 3'b010, 4'b1010, 4'b1100); // AND: 1010 & 1100 = 1000, C=0
        run_vec("V07", 3'b010, 4'b1111, 4'b1111); // AND: 1111 & 1111 = 1111 (cout_raw=1 gate ve 0), C=0
        run_vec("V08", 3'b010, 4'b1111, 4'b0000); // AND: 1111 & 0000 = 0000 (mask 0), C=0
        run_vec("V09", 3'b011, 4'b1010, 4'b0101); // OR: 1010 | 0101 = 1111, C=0
        run_vec("V10", 3'b011, 4'b0000, 4'b0000); // OR: 0000 | 0000 = 0000 (toan 0), C=0
        run_vec("V11", 3'b011, 4'b1111, 4'b1111); // OR: 1111 | 1111 = 1111 (cout_raw=1 gate ve 0), C=0
        run_vec("V12", 3'b100, 4'b1010, 4'b1100); // XOR: 1010 ^ 1100 = 0110, C=0
        run_vec("V13", 3'b100, 4'b1111, 4'b1111); // XOR: 1111 ^ 1111 = 0000 (cout_raw=1 gate ve 0), C=0
        run_vec("V14", 3'b100, 4'b1010, 4'b0101); // XOR: 1010 ^ 0101 = 1111 (bit dao), C=0
        run_vec("V15", 3'b101, 4'b1010, 4'b0000); // NOT: ~1010 = 0101 (B=0000), C=0
        run_vec("V16", 3'b101, 4'b1010, 4'b1111); // NOT: ~1010 = 0101 (B=1111, doc lap B), C=0
        run_vec("V17", 3'b101, 4'b0000, 4'b1010); // NOT: ~0000 = 1111 (toan 1), C=0
        run_vec("V18", 3'b110, 4'b0101, 4'b0000); // SHL: {0101[2:0], 0} = 1010, C=0
        run_vec("V19", 3'b110, 4'b1000, 4'b1111); // SHL: {1000[2:0], 0} = 0000 (A3=1 rot, khong sang Cout), C=0
        run_vec("V20", 3'b110, 4'b1111, 4'b1111); // SHL: {1111[2:0], 0} = 1110 (R0=0, cout_raw=1 gate ve 0), C=0
        run_vec("V21", 3'b111, 4'b1010, 4'b0000); // SHR: {0, 1010[3:1]} = 0101, C=0
        run_vec("V22", 3'b111, 4'b0001, 4'b1111); // SHR: {0, 0001[3:1]} = 0000 (A0=1 rot, khong sang Cout), C=0
        run_vec("V23", 3'b111, 4'b1111, 4'b1111); // SHR: {0, 1111[3:1]} = 0111 (R3=0, cout_raw=1 gate ve 0), C=0
        $finish;
    end
endmodule
