module traffic_light(
    input wire clk,
    input wire rst,
    output reg red,
    output reg yellow,
    output reg green
);
    localparam RED = 2'd0, GREEN = 2'd1, YELLOW = 2'd2;
    reg [1:0] state;
    reg [2:0] timer;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            state <= RED;
            timer <= 3'd0;
        end else begin
            timer <= timer + 3'd1;
            case (state)
                RED: if (timer == 3'd4) begin state <= GREEN; timer <= 0; end
                GREEN: if (timer == 3'd4) begin state <= YELLOW; timer <= 0; end
                YELLOW: if (timer == 3'd1) begin state <= RED; timer <= 0; end
            endcase
        end
    end

    always @(*) begin
        red = (state == RED);
        green = (state == GREEN);
        yellow = (state == YELLOW);
    end
endmodule

module tb_traffic_light;
    reg clk = 0, rst = 1;
    wire red, yellow, green;

    traffic_light dut(.clk(clk), .rst(rst), .red(red), .yellow(yellow), .green(green));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t R=%b Y=%b G=%b", $time, red, yellow, green);
        #12 rst = 0;
        #140 $finish;
    end
endmodule
