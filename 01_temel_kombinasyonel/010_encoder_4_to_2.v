module encoder4x2(
    input wire [3:0] y,
    output reg [1:0] a,
    output reg valid
);
    always @(*) begin
        valid = 1'b1;
        case (y)
            4'b0001: a = 2'd0;
            4'b0010: a = 2'd1;
            4'b0100: a = 2'd2;
            4'b1000: a = 2'd3;
            default: begin
                a = 2'd0;
                valid = 1'b0;
            end
        endcase
    end
endmodule

module tb_encoder4x2;
    reg [3:0] y;
    wire [1:0] a;
    wire valid;

    encoder4x2 dut(.y(y), .a(a), .valid(valid));

    initial begin
        y = 4'b0001; #1 $display("y=%b a=%d valid=%b", y, a, valid);
        y = 4'b0100; #1 $display("y=%b a=%d valid=%b", y, a, valid);
        y = 4'b0110; #1 $display("y=%b a=%d valid=%b", y, a, valid);
    end
endmodule
