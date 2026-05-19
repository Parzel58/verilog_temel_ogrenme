module vga_sync_640x480(
    input wire clk,
    input wire rst,
    output reg hsync,
    output reg vsync,
    output wire visible,
    output reg [9:0] x,
    output reg [9:0] y
);
    localparam H_VISIBLE = 640, H_FRONT = 16, H_SYNC = 96, H_BACK = 48, H_TOTAL = 800;
    localparam V_VISIBLE = 480, V_FRONT = 10, V_SYNC = 2, V_BACK = 33, V_TOTAL = 525;

    assign visible = (x < H_VISIBLE) && (y < V_VISIBLE);

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            x <= 0;
            y <= 0;
            hsync <= 1;
            vsync <= 1;
        end else begin
            if (x == H_TOTAL - 1) begin
                x <= 0;
                if (y == V_TOTAL - 1) y <= 0;
                else y <= y + 1;
            end else begin
                x <= x + 1;
            end

            hsync <= ~((x >= H_VISIBLE + H_FRONT) && (x < H_VISIBLE + H_FRONT + H_SYNC));
            vsync <= ~((y >= V_VISIBLE + V_FRONT) && (y < V_VISIBLE + V_FRONT + V_SYNC));
        end
    end
endmodule

module tb_vga_sync_640x480;
    reg clk = 0, rst = 1;
    wire hsync, vsync, visible;
    wire [9:0] x, y;

    vga_sync_640x480 dut(.clk(clk), .rst(rst), .hsync(hsync), .vsync(vsync), .visible(visible), .x(x), .y(y));
    always #1 clk = ~clk;

    initial begin
        #3 rst = 0;
        #2000 $display("x=%d y=%d visible=%b", x, y, visible);
        $finish;
    end
endmodule
