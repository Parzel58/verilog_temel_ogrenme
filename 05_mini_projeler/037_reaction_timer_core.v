module reaction_timer_core(
    input wire clk,
    input wire rst,
    input wire start,
    input wire press,
    output reg running,
    output reg done,
    output reg [15:0] ticks
);
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            running <= 0;
            done <= 0;
            ticks <= 0;
        end else begin
            if (start) begin
                running <= 1;
                done <= 0;
                ticks <= 0;
            end else if (running && !press) begin
                ticks <= ticks + 1;
            end else if (running && press) begin
                running <= 0;
                done <= 1;
            end
        end
    end
endmodule

module tb_reaction_timer_core;
    reg clk = 0, rst = 1, start = 0, press = 0;
    wire running, done;
    wire [15:0] ticks;

    reaction_timer_core dut(.clk(clk), .rst(rst), .start(start), .press(press),
                            .running(running), .done(done), .ticks(ticks));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t running=%b done=%b ticks=%d", $time, running, done, ticks);
        #10 rst = 0;
        #10 start = 1;
        #10 start = 0;
        #60 press = 1;
        #10 $finish;
    end
endmodule
