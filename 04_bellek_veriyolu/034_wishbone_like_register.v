module simple_register_bank(
    input wire clk,
    input wire rst,
    input wire we,
    input wire [1:0] addr,
    input wire [7:0] wdata,
    output reg [7:0] rdata
);
    reg [7:0] regs [0:3];

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            regs[0] <= 0; regs[1] <= 0; regs[2] <= 0; regs[3] <= 0;
        end else if (we) begin
            regs[addr] <= wdata;
        end
    end

    always @(*) begin
        rdata = regs[addr];
    end
endmodule

module tb_simple_register_bank;
    reg clk = 0, rst = 1, we = 0;
    reg [1:0] addr = 0;
    reg [7:0] wdata = 0;
    wire [7:0] rdata;

    simple_register_bank dut(.clk(clk), .rst(rst), .we(we), .addr(addr), .wdata(wdata), .rdata(rdata));
    always #5 clk = ~clk;

    initial begin
        #10 rst = 0;
        addr = 2'd1; wdata = 8'h55; we = 1; #10;
        we = 0; #1 $display("rdata=%h", rdata);
        $finish;
    end
endmodule
