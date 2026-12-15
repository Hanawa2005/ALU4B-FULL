// =============================================================================
// rtl/tb/tb_alu4_exhaustive.v
//
// Testbench quet vet can du 2048 to hop (8 opcodes x 16 A x 16 B) cho alu4_rtl.
// Xuat bang ket qua ra rtl/results/t70_rtl_exhaustive.csv va in cac truong hop bien.
// =============================================================================

`timescale 1ns / 1ps

module tb_alu4_exhaustive;

    reg  [3:0] A;
    reg  [3:0] B;
    reg  [2:0] S;
    wire [3:0] Result;
    wire       Cout;

    integer si, ai, bi;
    integer fd;
    integer total_cnt;

    alu4_rtl dut (
        .A      (A),
        .B      (B),
        .S      (S),
        .Result (Result),
        .Cout   (Cout)
    );

    function [23:0] op_name;
        input [2:0] sel;
        begin
            case (sel)
                3'b000: op_name = "ADD";
                3'b001: op_name = "SUB";
                3'b010: op_name = "AND";
                3'b011: op_name = "OR ";
                3'b100: op_name = "XOR";
                3'b101: op_name = "NOT";
                3'b110: op_name = "SHL";
                3'b111: op_name = "SHR";
                default: op_name = "UNK";
            endcase
        end
    endfunction

    task print_case;
        input [127:0] tag;
        input [2:0]   s_in;
        input [3:0]   a_in;
        input [3:0]   b_in;
        begin
            S = s_in;
            A = a_in;
            B = b_in;
            #1;
            $display("CORNER | %-18s | S=%03b A=%04b(%2d) B=%04b(%2d) -> Cout=%0b Result=%04b(%2d)",
                     tag, S, A, A, B, B, Cout, Result, Result);
        end
    endtask

    initial begin
        fd = $fopen("rtl/results/t70_rtl_exhaustive.csv", "w");
        if (fd == 0) begin
            $display("ERROR: Khong mo duoc rtl/results/t70_rtl_exhaustive.csv");
            $finish_and_return(1);
        end

        $fwrite(fd, "S,op,A,B,Result,Cout\n");
        total_cnt = 0;

        for (si = 0; si < 8; si = si + 1) begin
            for (ai = 0; ai < 16; ai = ai + 1) begin
                for (bi = 0; bi < 16; bi = bi + 1) begin
                    S = si[2:0];
                    A = ai[3:0];
                    B = bi[3:0];
                    #1;
                    case (si)
                        0: $fwrite(fd, "%0d,ADD,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        1: $fwrite(fd, "%0d,SUB,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        2: $fwrite(fd, "%0d,AND,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        3: $fwrite(fd, "%0d,OR,%0d,%0d,%0d,%0d\n",  S, A, B, Result, Cout);
                        4: $fwrite(fd, "%0d,XOR,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        5: $fwrite(fd, "%0d,NOT,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        6: $fwrite(fd, "%0d,SHL,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                        7: $fwrite(fd, "%0d,SHR,%0d,%0d,%0d,%0d\n", S, A, B, Result, Cout);
                    endcase
                    total_cnt = total_cnt + 1;
                end
            end
        end

        $fclose(fd);
        $display("=== EXHAUSTIVE SWEEP HOAN TAT: %0d vectors ghi ra rtl/results/t70_rtl_exhaustive.csv ===", total_cnt);
        $display("=== KIEM TRA RIENG CAC TRUONG HOP BIEN ===");
        print_case("ADD 0+0",       3'b000, 4'd0,  4'd0);
        print_case("ADD 15+1",      3'b000, 4'd15, 4'd1);
        print_case("ADD 15+15",     3'b000, 4'd15, 4'd15);
        print_case("SUB 0-0",       3'b001, 4'd0,  4'd0);
        print_case("SUB 0-1",       3'b001, 4'd0,  4'd1);
        print_case("SUB 5-5",       3'b001, 4'd5,  4'd5);
        print_case("SUB 15-0",      3'b001, 4'd15, 4'd0);
        print_case("NOT 10 (B=0)",  3'b101, 4'd10, 4'd0);
        print_case("NOT 10 (B=15)", 3'b101, 4'd10, 4'd15);
        print_case("SHL 8",         3'b110, 4'd8,  4'd15);
        print_case("SHL 15",        3'b110, 4'd15, 4'd15);
        print_case("SHR 1",         3'b111, 4'd1,  4'd15);
        print_case("SHR 15",        3'b111, 4'd15, 4'd15);
        $finish;
    end

endmodule
