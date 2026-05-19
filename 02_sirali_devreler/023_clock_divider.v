module clock_divider #(
    parameter DIV = 4
)(
    input wire clk,
    input wire rst,
    output reg slow_clk
);
    integer count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            count <= 0;
            slow_clk <= 1'b0;
        end else if (count == DIV - 1) begin
            count <= 0;
            slow_clk <= ~slow_clk;
        end else begin
            count <= count + 1;
        end
    end
endmodule

module tb_clock_divider;
    reg clk = 0, rst = 1;
    wire slow_clk;

    clock_divider #(.DIV(3)) dut(.clk(clk), .rst(rst), .slow_clk(slow_clk));
    always #2 clk = ~clk;

    initial begin
        $monitor("t=%0t slow=%b", $time, slow_clk);
        #5 rst = 0;
        #80 $finish;
    end
endmodule
