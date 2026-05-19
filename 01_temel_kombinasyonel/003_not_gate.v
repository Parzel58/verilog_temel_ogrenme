module not_gate(
    input wire a,
    output wire y
);
    assign y = ~a;
endmodule

module tb_not_gate;
    reg a;
    wire y;

    not_gate dut(.a(a), .y(y));

    initial begin
        a = 0; #1 $display("a=%b y=%b", a, y);
        a = 1; #1 $display("a=%b y=%b", a, y);
    end
endmodule
