module uart_tx_simple #(
    parameter CLKS_PER_BIT = 4
)(
    input wire clk,
    input wire rst,
    input wire start,
    input wire [7:0] data,
    output reg tx,
    output reg busy
);
    localparam IDLE = 2'd0, START = 2'd1, DATA = 2'd2, STOP = 2'd3;
    reg [1:0] state;
    reg [2:0] bit_index;
    integer clk_count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            state <= IDLE;
            tx <= 1'b1;
            busy <= 1'b0;
            bit_index <= 0;
            clk_count <= 0;
        end else begin
            case (state)
                IDLE: begin
                    tx <= 1'b1;
                    busy <= 1'b0;
                    if (start) begin
                        state <= START;
                        busy <= 1'b1;
                        clk_count <= 0;
                    end
                end
                START: begin
                    tx <= 1'b0;
                    if (clk_count == CLKS_PER_BIT - 1) begin
                        clk_count <= 0;
                        bit_index <= 0;
                        state <= DATA;
                    end else clk_count <= clk_count + 1;
                end
                DATA: begin
                    tx <= data[bit_index];
                    if (clk_count == CLKS_PER_BIT - 1) begin
                        clk_count <= 0;
                        if (bit_index == 7) state <= STOP;
                        else bit_index <= bit_index + 1;
                    end else clk_count <= clk_count + 1;
                end
                STOP: begin
                    tx <= 1'b1;
                    if (clk_count == CLKS_PER_BIT - 1) state <= IDLE;
                    else clk_count <= clk_count + 1;
                end
            endcase
        end
    end
endmodule

module tb_uart_tx_simple;
    reg clk = 0, rst = 1, start = 0;
    reg [7:0] data = 8'hA5;
    wire tx, busy;

    uart_tx_simple dut(.clk(clk), .rst(rst), .start(start), .data(data), .tx(tx), .busy(busy));
    always #1 clk = ~clk;

    initial begin
        $monitor("t=%0t tx=%b busy=%b", $time, tx, busy);
        #3 rst = 0;
        #4 start = 1;
        #2 start = 0;
        #120 $finish;
    end
endmodule
