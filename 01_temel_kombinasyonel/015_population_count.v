module popcount8(
    input wire [7:0] data,
    output reg [3:0] count
);
    integer i;

    always @(*) begin
        count = 4'd0;
        for (i = 0; i < 8; i = i + 1) begin
            count = count + data[i];
        end
    end
endmodule

module tb_popcount8;
    reg [7:0] data;
    wire [3:0] count;

    popcount8 dut(.data(data), .count(count));

    initial begin
        data = 8'b1011_0001; #1 $display("count=%d", count);
        data = 8'b1111_1111; #1 $display("count=%d", count);
    end
endmodule
