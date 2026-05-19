module comparator4(
    input wire [3:0] a,
    input wire [3:0] b,
    output wire eq,
    output wire gt,
    output wire lt
);
    assign eq = (a == b);
    assign gt = (a > b);
    assign lt = (a < b);
endmodule

module tb_comparator4;
    reg [3:0] a, b;
    wire eq, gt, lt;

    comparator4 dut(.a(a), .b(b), .eq(eq), .gt(gt), .lt(lt));

    initial begin
        a = 4; b = 4; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
        a = 7; b = 3; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
        a = 2; b = 9; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
    end
endmodule
