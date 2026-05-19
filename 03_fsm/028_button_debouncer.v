module debouncer #(
    parameter COUNT_MAX = 4
)(
    input wire clk,
    input wire rst,
    input wire noisy,
    output reg clean
);
    reg last;
    integer count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            clean <= 1'b0;
            last <= 1'b0;
            count <= 0;
        end else if (noisy == last) begin
            if (count < COUNT_MAX) count <= count + 1;
            else clean <= noisy;
        end else begin
            last <= noisy;
            count <= 0;
        end
    end
endmodule

module tb_debouncer;
    reg clk = 0, rst = 1, noisy = 0;
    wire clean;

    debouncer #(.COUNT_MAX(3)) dut(.clk(clk), .rst(rst), .noisy(noisy), .clean(clean));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t noisy=%b clean=%b", $time, noisy, clean);
        #12 rst = 0;
        #8 noisy = 1; #10 noisy = 0; #10 noisy = 1;
        #50 noisy = 0;
        #50 $finish;
    end
endmodule
