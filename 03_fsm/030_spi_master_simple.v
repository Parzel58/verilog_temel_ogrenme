module spi_master_simple(
    input wire clk,
    input wire rst,
    input wire start,
    input wire [7:0] data,
    output reg sclk,
    output reg mosi,
    output reg cs,
    output reg done
);
    reg [3:0] bit_count;
    reg [7:0] shifter;
    reg active;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            sclk <= 0;
            mosi <= 0;
            cs <= 1;
            done <= 0;
            bit_count <= 0;
            shifter <= 0;
            active <= 0;
        end else begin
            done <= 0;
            if (start && !active) begin
                active <= 1;
                cs <= 0;
                shifter <= data;
                bit_count <= 8;
            end else if (active) begin
                sclk <= ~sclk;
                if (sclk == 0) begin
                    mosi <= shifter[7];
                    shifter <= {shifter[6:0], 1'b0};
                    bit_count <= bit_count - 1;
                    if (bit_count == 1) begin
                        active <= 0;
                        cs <= 1;
                        done <= 1;
                    end
                end
            end
        end
    end
endmodule

module tb_spi_master_simple;
    reg clk = 0, rst = 1, start = 0;
    wire sclk, mosi, cs, done;

    spi_master_simple dut(.clk(clk), .rst(rst), .start(start), .data(8'h3C),
                          .sclk(sclk), .mosi(mosi), .cs(cs), .done(done));
    always #2 clk = ~clk;

    initial begin
        $monitor("t=%0t cs=%b sclk=%b mosi=%b done=%b", $time, cs, sclk, mosi, done);
        #5 rst = 0;
        #5 start = 1;
        #4 start = 0;
        #100 $finish;
    end
endmodule
