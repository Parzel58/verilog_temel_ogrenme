module pwm8(
    input wire clk,
    input wire rst,
    input wire [7:0] duty,
    output reg pwm
);
    reg [7:0] count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            count <= 8'd0;
            pwm <= 1'b0;
        end else begin
            count <= count + 8'd1;
            pwm <= (count < duty);
        end
    end
endmodule

module tb_pwm8;
    reg clk = 0, rst = 1;
    reg [7:0] duty = 8'd64;
    wire pwm;

    pwm8 dut(.clk(clk), .rst(rst), .duty(duty), .pwm(pwm));
    always #1 clk = ~clk;

    initial begin
        $monitor("t=%0t pwm=%b", $time, pwm);
        #3 rst = 0;
        #40 duty = 8'd192;
        #60 $finish;
    end
endmodule
