module register8(
    input wire clk,
    input wire rst,
    input wire en,
    input wire [7:0] d,
    output reg [7:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 8'd0;
        else if (en) q <= d;
    end
endmodule

module tb_register8;
    reg clk = 0, rst = 1, en = 0;
    reg [7:0] d = 0;
    wire [7:0] q;

    register8 dut(.clk(clk), .rst(rst), .en(en), .d(d), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t en=%b d=%d q=%d", $time, en, d, q);
        #10 rst = 0;
        #4 d = 8'd15; en = 1;
        #10 en = 0; d = 8'd99;
        #10 en = 1;
        #10 $finish;
    end
endmodule
