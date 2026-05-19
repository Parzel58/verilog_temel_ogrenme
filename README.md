# Verilog Temel Ogrenme

Bu repo Verilog'a yeni baslayan biri icin sirali bir calisma arshividir.
Dosya numaralarini takip ederek kombinasyonel devrelerden sirali devrelere, FSM'e, bellek konularina ve mini projelere ilerleyebilirsin.

## Klasorler

- `01_temel_kombinasyonel/`: gate, toplayici, mux, decoder, ALU gibi temel devreler
- `02_sirali_devreler/`: clock, reset, flip-flop, register, sayac ve PWM
- `03_fsm/`: finite state machine, trafik lambasi, debouncer, UART/SPI fikirleri
- `04_bellek_veriyolu/`: RAM, ROM, FIFO, register bank ve seven segment
- `05_mini_projeler/`: VGA sync, reaction timer, stopwatch ve kucuk CPU parcalari

## Nasil Calistirilir?

Icarus Verilog kuruluysa tek dosya calistirma:

```sh
iverilog -o sim 01_temel_kombinasyonel/001_and_gate.v
vvp sim
```

PowerShell ile tum dersleri derleme:

```powershell
./scripts/run_all.ps1
```

GTKWave ile dalga formu gormek istersen testbench dosyalarina `$dumpfile` ve `$dumpvars` ekleyebilirsin.

## Ogrenme Sirasi

| No | Klasor | Ders | Konu |
| --- | --- | --- | --- |
| 001 | `01_temel_kombinasyonel` | and gate | assign ve bit operatoru |
| 002 | `01_temel_kombinasyonel` | or gate | OR kapisi |
| 003 | `01_temel_kombinasyonel` | not gate | NOT kapisi |
| 004 | `01_temel_kombinasyonel` | xor gate | XOR kapisi |
| 005 | `01_temel_kombinasyonel` | half adder | yarim toplayici |
| 006 | `01_temel_kombinasyonel` | full adder | tam toplayici |
| 007 | `01_temel_kombinasyonel` | mux 2 to 1 | secici devre |
| 008 | `01_temel_kombinasyonel` | mux 4 to 1 | case ile secici |
| 009 | `01_temel_kombinasyonel` | decoder 2 to 4 | decoder mantigi |
| 010 | `01_temel_kombinasyonel` | encoder 4 to 2 | encoder mantigi |
| 011 | `01_temel_kombinasyonel` | comparator | karsilastirici |
| 012 | `01_temel_kombinasyonel` | simple alu | aritmetik mantik birimi |
| 013 | `01_temel_kombinasyonel` | priority encoder | oncelikli encoder |
| 014 | `01_temel_kombinasyonel` | barrel shifter | kaydirma islemleri |
| 015 | `01_temel_kombinasyonel` | population count | bit sayma |
| 016 | `02_sirali_devreler` | d flip flop | clock ve reset |
| 017 | `02_sirali_devreler` | register 8 bit | enable sinyali |
| 018 | `02_sirali_devreler` | up counter | artan sayac |
| 019 | `02_sirali_devreler` | down counter | azalan sayac |
| 020 | `02_sirali_devreler` | mod n counter | parametreli sayac |
| 021 | `02_sirali_devreler` | shift register left | kaydirma registeri |
| 022 | `02_sirali_devreler` | johnson counter | ozel sayac |
| 023 | `02_sirali_devreler` | clock divider | frekans bolucu |
| 024 | `02_sirali_devreler` | edge detector | yukselen kenar yakalama |
| 025 | `02_sirali_devreler` | pwm generator | duty cycle uretme |
| 026 | `03_fsm` | sequence detector 101 | FSM girisi |
| 027 | `03_fsm` | traffic light | durum makinesi |
| 028 | `03_fsm` | button debouncer | buton titresimi filtreleme |
| 029 | `03_fsm` | uart tx simple | seri veri gonderme |
| 030 | `03_fsm` | spi master simple | SPI mantigi |
| 031 | `04_bellek_veriyolu` | single port ram | RAM modelleme |
| 032 | `04_bellek_veriyolu` | rom lookup | ROM tablosu |
| 033 | `04_bellek_veriyolu` | fifo simple | kuyruk mantigi |
| 034 | `04_bellek_veriyolu` | wishbone like register | basit register haritasi |
| 035 | `04_bellek_veriyolu` | seven segment decoder | display surme |
| 036 | `05_mini_projeler` | vga sync 640x480 | goruntu zamanlama |
| 037 | `05_mini_projeler` | reaction timer core | oyun cekirdegi |
| 038 | `05_mini_projeler` | stopwatch | sayac tabanli kronometre |
| 039 | `05_mini_projeler` | simple cpu alu control | islem kodu cozme |
| 040 | `05_mini_projeler` | tiny accumulator cpu | kucuk islemci fikri |
