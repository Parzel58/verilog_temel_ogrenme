module rising_edge_detector(
    input wire clk,
    input wire rst,
    input wire sig,
    output wire pulse
);
    reg sig_d;

    always @(posedge clk or posedge rst) begin
        if (rst) sig_d <= 1'b0;
        else sig_d <= sig;
    end

    assign pulse = sig & ~sig_d;
endmodule

module tb_rising_edge_detector;
    reg clk = 0, rst = 1, sig = 0;
    wire pulse;

    rising_edge_detector dut(.clk(clk), .rst(rst), .sig(sig), .pulse(pulse));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t sig=%b pulse=%b", $time, sig, pulse);
        #12 rst = 0;
        #8 sig = 1;
        #20 sig = 0;
        #10 sig = 1;
        #20 $finish;
    end
endmodule
