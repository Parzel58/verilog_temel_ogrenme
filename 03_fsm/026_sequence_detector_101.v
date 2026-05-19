module seq_detector_101(
    input wire clk,
    input wire rst,
    input wire din,
    output reg found
);
    localparam S0 = 2'd0, S1 = 2'd1, S10 = 2'd2;
    reg [1:0] state, next_state;

    always @(*) begin
        found = 1'b0;
        case (state)
            S0: next_state = din ? S1 : S0;
            S1: next_state = din ? S1 : S10;
            S10: begin
                next_state = din ? S1 : S0;
                found = din;
            end
            default: next_state = S0;
        endcase
    end

    always @(posedge clk or posedge rst) begin
        if (rst) state <= S0;
        else state <= next_state;
    end
endmodule

module tb_seq_detector_101;
    reg clk = 0, rst = 1, din = 0;
    wire found;
    reg [7:0] data = 8'b1011_0101;

    seq_detector_101 dut(.clk(clk), .rst(rst), .din(din), .found(found));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t din=%b found=%b", $time, din, found);
        #12 rst = 0;
        for (integer i = 7; i >= 0; i = i - 1) begin
            din = data[i];
            #10;
        end
        $finish;
    end
endmodule
