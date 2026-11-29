Title: Billing
Order: 14
Summary: Billing records, service tiers, billable item types and prices, for staff.
Screens: billing, billing/records, billing/service-tiers, billing/billable-item-types, billing/service-prices

- **Records** lists billing records by status (pending, approved, billed, paid, disputed, cancelled), cost centre,
  funder and period. Select records to approve them, or export them as CSV.
- **Service Tiers** sets tiers such as standard or premium, with a price multiplier, a discount, and booking limits.
  **Create Service Tier** adds one, and its actions edit or delete it.

    ![](shot:steps-cupcake/billing-01-tier)

    ![](shot:steps-cupcake/billing-02-tiers)

    ![](shot:steps-cupcake/billing-03-delete)

- **Item Types** are what is billed, each one of three kinds, with a default unit and whether records need approval:
    - **Staff time**: the staff hours of a completed instrument job, by the hour.
    - **Instrument time**: the hours of a finished, approved booking, and the instrument hours of a completed job, by
      the hour.
    - **Reagent cost**: each quantity reserved from a stored reagent, by the unit. Deleting the reservation removes
      its charge while it is still pending.

    **Add Item Type** adds one: its name, what it is billed as, and its unit, which follows from what is billed.

    ![](shot:steps-cupcake/billing-04-item-type)

    ![](shot:steps-cupcake/billing-05-item-types)

- **Prices** sets the price of each item type for each tier: base price, currency, unit, minimum charge, setup fee,
  bulk discount and the period it applies to.

![](shot:gui-cupcake/cupcake-billing-records)

![](shot:gui-cupcake/cupcake-billing-tiers)

![](shot:gui-cupcake/cupcake-billing-prices)

Billing records are created automatically, priced for the user's service tier. A kind with no current price for that
tier is not billed.

A quote for a service is worked out from an instrument, a tier, an item type and a quantity, and downloaded.
