module fifo_simple #(
    parameter DEPTH = 8,
    parameter WIDTH = 8
)(
    input wire clk,
    input wire rst,
    input wire wr_en,
    input wire rd_en,
    input wire [WIDTH-1:0] din,
    output reg [WIDTH-1:0] dout,
    output wire full,
    output wire empty
);
    reg [WIDTH-1:0] mem [0:DEPTH-1];
    reg [2:0] wr_ptr, rd_ptr;
    reg [3:0] count;

    assign full = (count == DEPTH);
    assign empty = (count == 0);

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            wr_ptr <= 0;
            rd_ptr <= 0;
            count <= 0;
            dout <= 0;
        end else begin
            if (wr_en && !full) begin
                mem[wr_ptr] <= din;
                wr_ptr <= wr_ptr + 1'b1;
                count <= count + 1'b1;
            end
            if (rd_en && !empty) begin
                dout <= mem[rd_ptr];
                rd_ptr <= rd_ptr + 1'b1;
                count <= count - 1'b1;
            end
        end
    end
endmodule

module tb_fifo_simple;
    reg clk = 0, rst = 1, wr_en = 0, rd_en = 0;
    reg [7:0] din = 0;
    wire [7:0] dout;
    wire full, empty;

    fifo_simple dut(.clk(clk), .rst(rst), .wr_en(wr_en), .rd_en(rd_en),
                    .din(din), .dout(dout), .full(full), .empty(empty));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t din=%d dout=%d full=%b empty=%b", $time, din, dout, full, empty);
        #10 rst = 0;
        din = 8'd10; wr_en = 1; #10;
        din = 8'd20; #10;
        wr_en = 0; rd_en = 1; #20;
        $finish;
    end
endmodule
