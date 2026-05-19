module cpu_alu_control(
    input wire [2:0] opcode,
    output reg reg_write,
    output reg mem_write,
    output reg [2:0] alu_op
);
    always @(*) begin
        reg_write = 0;
        mem_write = 0;
        alu_op = 3'b000;

        case (opcode)
            3'b000: begin reg_write = 1; alu_op = 3'b000; end // ADD
            3'b001: begin reg_write = 1; alu_op = 3'b001; end // SUB
            3'b010: begin reg_write = 1; alu_op = 3'b010; end // AND
            3'b011: begin reg_write = 1; alu_op = 3'b011; end // OR
            3'b100: begin mem_write = 1; alu_op = 3'b000; end // STORE
            default: begin reg_write = 0; mem_write = 0; alu_op = 3'b000; end
        endcase
    end
endmodule

module tb_cpu_alu_control;
    reg [2:0] opcode;
    wire reg_write, mem_write;
    wire [2:0] alu_op;

    cpu_alu_control dut(.opcode(opcode), .reg_write(reg_write), .mem_write(mem_write), .alu_op(alu_op));

    initial begin
        for (integer i = 0; i < 6; i = i + 1) begin
            opcode = i[2:0];
            #1 $display("op=%b rw=%b mw=%b alu=%b", opcode, reg_write, mem_write, alu_op);
        end
    end
endmodule
