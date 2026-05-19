module stopwatch(
    input wire clk,
    input wire rst,
    input wire run,
    output reg [15:0] value
);
    always @(posedge clk or posedge rst) begin
        if (rst) value <= 16'd0;
        else if (run) value <= value + 16'd1;
    end
endmodule

module tb_stopwatch;
    reg clk = 0, rst = 1, run = 0;
    wire [15:0] value;

    stopwatch dut(.clk(clk), .rst(rst), .run(run), .value(value));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t value=%d", $time, value);
        #10 rst = 0; run = 1;
        #50 run = 0;
        #30 run = 1;
        #30 $finish;
    end
endmodule
