import React from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateFormField } from '../store/interactionSlice';

export const InteractionForm = () => {
  const dispatch = useDispatch();
  const { formData } = useSelector((state) => state.interaction);

  const updateField = (field, value) => {
    dispatch(updateFormField({ field, value }));
  };

  const dateValue = (dateString) => {
    if (!dateString) return '';
    return String(dateString).slice(0, 10);
  };

  const Field = ({ label, field, placeholder, type = 'text', className = '' }) => (
    <div className={className}>
      <label className="mb-2 block text-sm font-semibold text-[#3f3f46]">{label}</label>
      <input
        type={type}
        value={type === 'date' ? dateValue(formData[field]) : formData[field] || ''}
        onChange={(event) => updateField(field, event.target.value)}
        placeholder={placeholder}
        className="h-11 w-full rounded-md border border-[#d7d7dc] bg-white px-3 text-sm text-[#18181b] outline-none transition focus:border-[#1f2937] focus:ring-2 focus:ring-[#1f2937]/10"
      />
    </div>
  );

  const TextArea = ({ label, field, placeholder, rows = 4 }) => (
    <div>
      <label className="mb-2 block text-sm font-semibold text-[#3f3f46]">{label}</label>
      <textarea
        value={formData[field] || ''}
        onChange={(event) => updateField(field, event.target.value)}
        placeholder={placeholder}
        rows={rows}
        className="w-full resize-y rounded-md border border-[#d7d7dc] bg-white px-3 py-3 text-sm text-[#18181b] outline-none transition focus:border-[#1f2937] focus:ring-2 focus:ring-[#1f2937]/10"
      />
    </div>
  );

  return (
    <section className="min-h-0 overflow-hidden rounded-lg bg-white shadow-sm ring-1 ring-black/5">
      <div className="h-full overflow-y-auto px-5 py-6 sm:px-6">
        <h1 className="text-2xl font-bold tracking-normal text-[#18181b]">Log HCP Interaction</h1>

        <div className="mt-7">
          <h2 className="mb-2 text-base font-bold text-[#3f3f46]">Interaction Details</h2>
          <div className="grid grid-cols-1 gap-x-5 gap-y-6 md:grid-cols-2">
            <Field label="HCP Name" field="hcp_name" placeholder="Dr. Smith" />

            <div>
              <label className="mb-2 block text-sm font-semibold text-[#3f3f46]">Interaction Type</label>
              <select
                value={formData.interaction_type || ''}
                onChange={(event) => updateField('interaction_type', event.target.value)}
                className="h-11 w-full rounded-md border border-[#d7d7dc] bg-white px-3 text-sm text-[#18181b] outline-none transition focus:border-[#1f2937] focus:ring-2 focus:ring-[#1f2937]/10"
              >
                <option value="">Select type</option>
                <option value="Meeting">Meeting</option>
                <option value="Call">Call</option>
                <option value="Email">Email</option>
                <option value="Conference">Conference</option>
                <option value="Virtual meeting">Virtual meeting</option>
              </select>
            </div>

            <Field label="Date" field="interaction_date" type="date" />
            <Field label="Time" field="interaction_time" type="time" />
            <Field label="Product" field="product_discussed" placeholder="Product X" />
          </div>
        </div>

        <div className="mt-7 space-y-6">
          <Field label="Attendees" field="attendees" placeholder="Enter names or search..." />
          <TextArea
            label="Topics Discussed"
            field="topics_discussed"
            placeholder="Product X efficiency, safety data, patient adherence..."
          />

          <label className="inline-flex cursor-pointer items-center gap-2 text-sm font-medium text-[#0077d9]">
            <input
              type="checkbox"
              checked={Boolean(formData.summarize_from_voice)}
              onChange={(event) => updateField('summarize_from_voice', event.target.checked)}
              className="h-4 w-4 rounded border-[#cbd5e1]"
            />
            Summarize from Voice Note (Requires Consent)
          </label>
        </div>

        <div className="mt-7">
          <h2 className="mb-3 text-base font-bold text-[#3f3f46]">Materials Shared / Samples Distributed</h2>
          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            <label className="flex h-11 cursor-pointer items-center gap-2 rounded-md border border-[#d7d7dc] bg-white px-3 text-sm font-semibold text-[#3f3f46]">
              <input
                type="checkbox"
                checked={Boolean(formData.brochures_shared)}
                onChange={(event) => updateField('brochures_shared', event.target.checked)}
                className="h-4 w-4 rounded border-[#cbd5e1]"
              />
              Brochures Shared
            </label>
            <TextArea label="Materials Shared" field="materials_shared" placeholder="Brochures, clinical study PDF..." rows={3} />
            <TextArea label="Samples Distributed" field="samples_distributed" placeholder="Starter samples, quantities..." rows={3} />
          </div>
        </div>

        <div className="mt-7 grid grid-cols-1 gap-5 md:grid-cols-2">
          <div>
            <label className="mb-2 block text-sm font-semibold text-[#3f3f46]">Sentiment</label>
            <select
              value={formData.sentiment || ''}
              onChange={(event) => updateField('sentiment', event.target.value)}
              className="h-11 w-full rounded-md border border-[#d7d7dc] bg-white px-3 text-sm text-[#18181b] outline-none transition focus:border-[#1f2937] focus:ring-2 focus:ring-[#1f2937]/10"
            >
              <option value="">Select sentiment</option>
              <option value="Positive">Positive</option>
              <option value="Neutral">Neutral</option>
              <option value="Negative">Negative</option>
            </select>
          </div>
          <Field label="AI Suggested Follow-ups" field="ai_suggested_followups" placeholder="Generated by assistant" />
        </div>

        <div className="mt-7 space-y-6">
          <TextArea label="Outcomes" field="outcomes" placeholder="Capture decisions, objections, and next steps..." rows={3} />
          <TextArea label="Follow-up Actions" field="follow_up_actions" placeholder="Schedule meeting, send study data, confirm sample request..." rows={3} />
          <TextArea label="Summary" field="summary" placeholder="AI-generated summary appears here..." rows={4} />
        </div>
      </div>
    </section>
  );
};

export default InteractionForm;
