module shift_left8(
    input wire clk,
    input wire rst,
    input wire serial_in,
    output reg [7:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 8'd0;
        else q <= {q[6:0], serial_in};
    end
endmodule

module tb_shift_left8;
    reg clk = 0, rst = 1, serial_in = 0;
    wire [7:0] q;

    shift_left8 dut(.clk(clk), .rst(rst), .serial_in(serial_in), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t serial=%b q=%b", $time, serial_in, q);
        #12 rst = 0;
        repeat (8) begin
            #10 serial_in = ~serial_in;
        end
        #10 $finish;
    end
endmodule
