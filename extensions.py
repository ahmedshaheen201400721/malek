from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from modules.base.model_inheritance import ModelExtension


class PartnerExtension(ModelExtension):
    _inherit = 'base.partner'

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_partners',
        verbose_name='Assigned To',
    )

    def pre_create(self):
        if self.phone:
            from modules.base.models.partner import Partner
            existing = Partner.objects.filter(phone=self.phone).first()
            if existing:
                assigned = (
                    existing.assigned_to
                    or getattr(existing.leads.order_by('-created_at').first(), 'assigned_to', None)
                )
                if assigned:
                    msg = f"A partner with phone '{self.phone}' already exists and is assigned to {assigned.name}."
                else:
                    msg = f"A partner with phone '{self.phone}' already exists."
                raise ValidationError(msg)


    def post_save(self):
        if not self.assigned_to_id:
            return
        # Sync assigned_to to all related leads that differ
        self.leads.exclude(assigned_to_id=self.assigned_to_id).update(
            assigned_to_id=self.assigned_to_id
        )


class LeadExtension(ModelExtension):
    _inherit = 'crm.lead'

    def pre_create(self):
        if not self.partner_id or self.assigned_to_id:
            return

        from modules.chat.models import Conversation
        conversation = (
            Conversation.objects
            .filter(social_partner=self.partner)
            .first()
        )
        if not conversation:
            return

        first_company_participant = conversation.get_company_participants().first()
        if first_company_participant and hasattr(first_company_participant, 'user'):
            try:
                self.assigned_to = first_company_participant.user
                if not self.partner.assigned_to_id:
                    type(self.partner).objects.filter(pk=self.partner_id).update(
                        assigned_to=first_company_participant.user
                    )
            except Exception:
                pass
