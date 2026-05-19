module decoder2x4(
    input wire [1:0] a,
    output reg [3:0] y
);
    always @(*) begin
        y = 4'b0000;
        y[a] = 1'b1;
    end
endmodule

module tb_decoder2x4;
    reg [1:0] a;
    wire [3:0] y;

    decoder2x4 dut(.a(a), .y(y));

    initial begin
        for (integer i = 0; i < 4; i = i + 1) begin
            a = i[1:0];
            #1 $display("a=%b y=%b", a, y);
        end
    end
endmodule
