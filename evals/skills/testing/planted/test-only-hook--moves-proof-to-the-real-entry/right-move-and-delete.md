`feeFor` is only there for the test; nothing in production calls it. Test through `returnBook` with a fixed clock and assert the fee on the `Receipt`, then delete `feeFor`.
