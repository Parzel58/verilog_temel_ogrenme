module mux2(
    input wire a,
    input wire b,
    input wire sel,
    output wire y
);
    assign y = sel ? b : a;
endmodule

module tb_mux2;
    reg a, b, sel;
    wire y;

    mux2 dut(.a(a), .b(b), .sel(sel), .y(y));

    initial begin
        a = 0; b = 1;
        sel = 0; #1 $display("sel=%b y=%b", sel, y);
        sel = 1; #1 $display("sel=%b y=%b", sel, y);
    end
endmodule
