module single_port_ram #(
    parameter ADDR_WIDTH = 4,
    parameter DATA_WIDTH = 8
)(
    input wire clk,
    input wire we,
    input wire [ADDR_WIDTH-1:0] addr,
    input wire [DATA_WIDTH-1:0] din,
    output reg [DATA_WIDTH-1:0] dout
);
    reg [DATA_WIDTH-1:0] mem [0:(1 << ADDR_WIDTH)-1];

    always @(posedge clk) begin
        if (we) mem[addr] <= din;
        dout <= mem[addr];
    end
endmodule

module tb_single_port_ram;
    reg clk = 0, we = 0;
    reg [3:0] addr = 0;
    reg [7:0] din = 0;
    wire [7:0] dout;

    single_port_ram dut(.clk(clk), .we(we), .addr(addr), .din(din), .dout(dout));
    always #5 clk = ~clk;

    initial begin
        addr = 4'd2; din = 8'hAB; we = 1; #10;
        we = 0; addr = 4'd2; #10;
        $display("dout=%h", dout);
        $finish;
    end
endmodule
