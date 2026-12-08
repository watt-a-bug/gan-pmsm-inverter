# U22 lower-cost sourcing trial

**Fabrication and 320 V operation remain on hold.** Reviewed December 8, 2026.

## Selected order code

U22 in this separate KiCad copy uses **RECOM R12C2T12/R-R**. Order **945-R12C2T12/R-RCT-ND** for small quantities from DigiKey. RECOM identifies `-R` as its tape-and-reel packaging and `-CT` as its moisture-barrier bag packaging for the same R12C2T12/R module. DigiKey can cut individual units from the reel. Its US listings showed **$7.80** for one cut-tape unit and **$9.64** for one bagged unit, a $1.84 saving before shipping and tax. [RECOM datasheet](https://recom-power.com/pdf/Econoline/R12C2T12_R.pdf) · [Cut tape](https://www.digikey.com/en/products/detail/recom-power/R12C2T12-R-R/25550763) · [Bag](https://www.digikey.com/en/products/detail/recom-power/R12C2T12-R-CT/25550744)

RECOM specifies **1.4 kV DC working isolation**, separate from the 5 kVAC one-minute test, and specifies 8 mm external creepage and clearance. The retained 36-pin SSOP footprint, feedback divider and isolated return preserve the existing configuration at about 12.09 V nominal. The prior model screened 35 mA nominal and 65 mA cases. See the [previous auxiliary rail and barrier review](iteration-2-verification.md). The printed schematic carried over from the 255 Ω Phase V trial shows the earlier bag order code.

The DigiKey India comparison page displayed ₹745.29 for the reel-derived part and ₹921.10 for the bagged part. [India pricing comparison](https://www.digikey.in/en/product-highlight/r/recom-power/rxcxtxx-r-series)

## Alternatives evaluated

- **RECOM RFM.** The linked selection table lists the 5 V-in, 5 V-out RFM-0505S. It specifies a 1 kV DC one-second input-to-output test and functional insulation. The datasheet provides no 320 V DC working rating. [RFM datasheet](https://recom-power.com/pdf/Econoline/RFM.pdf)
- **XP Power IHA0112S12.** The manufacturer explicitly lists 400 V DC working isolation, 10.8–13.2 V input, and unregulated 12 V output at 83 mA. Its through-hole SIP package, narrower input range, and lower specified common-mode transient immunity would require a new supply and layout qualification. [IHA01 datasheet](https://www.xppower.com/storage/portals/0/pdfs/SF_IHA01.pdf)
- **XP Power IMM0212S12.** The current datasheet gives a 250 VAC working rating and a 9–18 V input with 12 V, 167 mA output. It was also listed above the RECOM cut-tape price. [IMM02 datasheet](https://www.xppower.com/storage/portals/0/pdfs/SF_IMM02.pdf) · [TME India listing](https://www.tme.com/in/en/details/imm0212s12/dc-dc-converters/xp-power/)


## KiCad verification

KiCad 10.0.4 reported zero ERC findings, zero DRC violations, zero unconnected items and zero schematic parity findings under the saved project rules. The exported netlists matched on all 535 pin-to-net assignments, including the 36 U22 pin entries. Comparing the two copies confirmed that the schematic, board and local symbol differ only in the ordering-code text. [ERC report](u22-sourcing-erc.txt) · [DRC report](u22-sourcing-drc.json)
