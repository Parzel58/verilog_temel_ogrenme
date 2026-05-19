module priority_encoder8(
    input wire [7:0] req,
    output reg [2:0] code,
    output reg valid
);
    always @(*) begin
        valid = 1'b1;
        casex (req)
            8'b1xxxxxxx: code = 3'd7;
            8'b01xxxxxx: code = 3'd6;
            8'b001xxxxx: code = 3'd5;
            8'b0001xxxx: code = 3'd4;
            8'b00001xxx: code = 3'd3;
            8'b000001xx: code = 3'd2;
            8'b0000001x: code = 3'd1;
            8'b00000001: code = 3'd0;
            default: begin
                code = 3'd0;
                valid = 1'b0;
            end
        endcase
    end
endmodule

module tb_priority_encoder8;
    reg [7:0] req;
    wire [2:0] code;
    wire valid;

    priority_encoder8 dut(.req(req), .code(code), .valid(valid));

    initial begin
        req = 8'b00010010; #1 $display("code=%d valid=%b", code, valid);
        req = 8'b00000000; #1 $display("code=%d valid=%b", code, valid);
    end
endmodule
