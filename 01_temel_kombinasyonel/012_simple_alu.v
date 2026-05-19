module simple_alu(
    input wire [7:0] a,
    input wire [7:0] b,
    input wire [2:0] op,
    output reg [7:0] y
);
    always @(*) begin
        case (op)
            3'b000: y = a + b;
            3'b001: y = a - b;
            3'b010: y = a & b;
            3'b011: y = a | b;
            3'b100: y = a ^ b;
            default: y = 8'd0;
        endcase
    end
endmodule

module tb_simple_alu;
    reg [7:0] a, b;
    reg [2:0] op;
    wire [7:0] y;

    simple_alu dut(.a(a), .b(b), .op(op), .y(y));

    initial begin
        a = 8'd12; b = 8'd5;
        for (integer i = 0; i < 5; i = i + 1) begin
            op = i[2:0];
            #1 $display("op=%b y=%d", op, y);
        end
    end
endmodule
