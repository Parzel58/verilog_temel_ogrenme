module rom_lookup(
    input wire [3:0] addr,
    output reg [7:0] data
);
    always @(*) begin
        case (addr)
            4'd0: data = 8'h11;
            4'd1: data = 8'h22;
            4'd2: data = 8'h33;
            4'd3: data = 8'h44;
            default: data = 8'h00;
        endcase
    end
endmodule

module tb_rom_lookup;
    reg [3:0] addr;
    wire [7:0] data;

    rom_lookup dut(.addr(addr), .data(data));

    initial begin
        for (integer i = 0; i < 5; i = i + 1) begin
            addr = i[3:0];
            #1 $display("addr=%d data=%h", addr, data);
        end
    end
endmodule
