module seven_segment_decoder(
    input wire [3:0] hex,
    output reg [6:0] seg
);
    always @(*) begin
        case (hex)
            4'h0: seg = 7'b1000000;
            4'h1: seg = 7'b1111001;
            4'h2: seg = 7'b0100100;
            4'h3: seg = 7'b0110000;
            4'h4: seg = 7'b0011001;
            4'h5: seg = 7'b0010010;
            4'h6: seg = 7'b0000010;
            4'h7: seg = 7'b1111000;
            4'h8: seg = 7'b0000000;
            4'h9: seg = 7'b0010000;
            default: seg = 7'b1111111;
        endcase
    end
endmodule

module tb_seven_segment_decoder;
    reg [3:0] hex;
    wire [6:0] seg;

    seven_segment_decoder dut(.hex(hex), .seg(seg));

    initial begin
        for (integer i = 0; i < 10; i = i + 1) begin
            hex = i[3:0];
            #1 $display("hex=%h seg=%b", hex, seg);
        end
    end
endmodule
