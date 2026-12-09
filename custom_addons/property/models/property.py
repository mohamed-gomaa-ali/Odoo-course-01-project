from odoo import models, fields,api

# database model for the property app and their columns
class Property(models.Model):
    _name = 'property'

    name = fields.Char(required = True)
    description = fields.Char()
    post_code = fields.Char()
    date_availability = fields.Datetime(default = fields.Datetime.now())
    expected_price = fields.Float()
    selling_price = fields.Float()
    diff = fields.Float(compute = "_compute_diff")
    bed_rooms = fields.Integer()
    living_area = fields.Integer()
    garage = fields.Boolean()
    gardian_area = fields.Integer()
    gardian_oriantaition = fields.Selection(
        [
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West")
        ],
        default= "east"
    )
    owner_id = fields.Many2one('owner')
    tag_ids = fields.Many2many("tag")
    status = fields.Selection(
        [
            ('draft','Draft'),
            ('pending','Pending'),
            ('sold','Sold')
        ],
        default= "draft"
    )

    # buttons actions
    def action_draft(self):
        for rec in self:
            rec.status = 'draft'

    def action_pending(self):
        for rec in self:
            rec.status = 'pending'

    def action_sold(self):
        for rec in self:
            rec.status = 'sold'

    # compute method to calculate the difference between expected price and selling price
    @api.depends('expected_price', 'selling_price', 'owner_id.phone', 'status')
    def _compute_diff(self):
        for rec in self:
            print("Hello from depends method")
            print(rec)
            rec.diff = rec.expected_price - rec.selling_price

   # onchange method to show a warning message when the selling price is changed to a negative value
    @api.onchange('selling_price')
    def _onchange_selling_price(self):
        for rec in self:
            print("Hello from onchange method")
            print(rec)
            return {
                'warning': {
                    'title': "warning",
                    'message': "The selling price has been changed to a negative value: %s" % rec.selling_price,
                    'type': 'warning'
                }
            }

    # # Data tier constrains
    # # Make name as a Unique attribute in all rows
    # _sql_constraints = [
    #     ("unique_name", "unique('name')", "you enter an exist name")
    # ]
    #
    #
    # # Decorators
    # # check bedrooms filed if have 0 or not
    # @api.constrains('bed_rooms')
    # def _check_bedrooms_greater_zero(self):
    #     for record in self:
    #         if record.bed_rooms == 0:
    #             raise models.ValidationError("The number of bedrooms must be greater than zero.")
    #
    # # check living_area filed if have 0 or not
    # @api.constrains('living_area')
    # def _check_living_area_greater_zero(self):
    #     for record in self:
    #         if record.living_area == 0:
    #             raise models.ValidationError("The living area must be greater than zero.")
    #
    #
    # # CRUD methods: Create
    # @api.model_create_multi
    # def create(self, vals):
    #     record = super(Property, self).create(vals)
    #     print("Hello from Create method override")
    #     return record
    #
    # # CRUD methods: Read / Search / View
    # @api.model
    # def _search(self, domain, offset=0, limit=None, order=None):
    #     record = super(Property, self)._search(domain, offset=0, limit=None, order=None)
    #     print("Hello from Search method override")
    #     return record
    #
    # # CRUD methods: Update
    # def write(self, vals):
    #     record = super(Property, self).write(vals)
    #     print("Hello from Update method override")
    #     return record
    #
    # # CRUD methods: Delete
    # def unlink(self):
    #     record = super(Property, self).unlink()
    #     print("Hello from Delete method override")
    #     return record