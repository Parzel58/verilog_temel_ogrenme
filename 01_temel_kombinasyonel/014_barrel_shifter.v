module barrel_shifter8(
    input wire [7:0] data,
    input wire [2:0] amount,
    input wire dir,
    output wire [7:0] y
);
    assign y = dir ? (data >> amount) : (data << amount);
endmodule

module tb_barrel_shifter8;
    reg [7:0] data;
    reg [2:0] amount;
    reg dir;
    wire [7:0] y;

    barrel_shifter8 dut(.data(data), .amount(amount), .dir(dir), .y(y));

    initial begin
        data = 8'b0001_1010;
        amount = 3'd2; dir = 0; #1 $display("left  = %b", y);
        amount = 3'd2; dir = 1; #1 $display("right = %b", y);
    end
endmodule
