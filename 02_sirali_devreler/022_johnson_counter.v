module johnson_counter4(
    input wire clk,
    input wire rst,
    output reg [3:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 4'b0000;
        else q <= {~q[0], q[3:1]};
    end
endmodule

module tb_johnson_counter4;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    johnson_counter4 dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%b", $time, q);
        #12 rst = 0;
        #90 $finish;
    end
endmodule
