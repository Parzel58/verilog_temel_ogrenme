// 001 - AND gate
// Calistirma: iverilog -o sim 001_and_gate.v && vvp sim

module and_gate(
    input wire a,
    input wire b,
    output wire y
);
    assign y = a & b;
endmodule

module tb_and_gate;
    reg a, b;
    wire y;

    and_gate dut(.a(a), .b(b), .y(y));

    initial begin
        $display("a b | y");
        for (integer i = 0; i < 4; i = i + 1) begin
            {a, b} = i[1:0];
            #1 $display("%b %b | %b", a, b, y);
        end
    end
endmodule
