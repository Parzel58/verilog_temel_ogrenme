module mux4(
    input wire [3:0] d,
    input wire [1:0] sel,
    output reg y
);
    always @(*) begin
        case (sel)
            2'b00: y = d[0];
            2'b01: y = d[1];
            2'b10: y = d[2];
            default: y = d[3];
        endcase
    end
endmodule

module tb_mux4;
    reg [3:0] d;
    reg [1:0] sel;
    wire y;

    mux4 dut(.d(d), .sel(sel), .y(y));

    initial begin
        d = 4'b1010;
        for (integer i = 0; i < 4; i = i + 1) begin
            sel = i[1:0];
            #1 $display("sel=%b y=%b", sel, y);
        end
    end
endmodule
