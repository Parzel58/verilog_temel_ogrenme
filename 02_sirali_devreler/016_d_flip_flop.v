module d_ff(
    input wire clk,
    input wire rst,
    input wire d,
    output reg q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 1'b0;
        else q <= d;
    end
endmodule

module tb_d_ff;
    reg clk = 0, rst = 1, d = 0;
    wire q;

    d_ff dut(.clk(clk), .rst(rst), .d(d), .q(q));

    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t rst=%b d=%b q=%b", $time, rst, d, q);
        #12 rst = 0;
        #8 d = 1;
        #10 d = 0;
        #10 d = 1;
        #15 $finish;
    end
endmodule
