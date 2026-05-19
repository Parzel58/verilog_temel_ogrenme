module mod_counter #(
    parameter N = 10,
    parameter WIDTH = 4
)(
    input wire clk,
    input wire rst,
    output reg [WIDTH-1:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= {WIDTH{1'b0}};
        else if (q == N - 1) q <= {WIDTH{1'b0}};
        else q <= q + 1'b1;
    end
endmodule

module tb_mod_counter;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    mod_counter #(.N(6), .WIDTH(4)) dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%d", $time, q);
        #12 rst = 0;
        #80 $finish;
    end
endmodule
