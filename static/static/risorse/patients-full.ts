const patients = [
  {
    id: '84c1f46b-c13f-40f3-b3f1-849012500001', name: 'Alex Rossi', dateOfBirth: '1984-05-12', ssn: '120584-111A', gender: 'other', occupation: 'Teacher',
    entries: [
      { id: '84c1f46b-c13f-40f3-b3f1-849012500011', date: '2021-03-15', type: 'Hospital', specialist: 'Dr Costa', diagnosisCodes: ['S62.5'], description: 'Thumb injury after a fall.', discharge: { date: '2021-03-17', criteria: 'Pain controlled and follow-up arranged.' } },
      { id: '84c1f46b-c13f-40f3-b3f1-849012500012', date: '2022-04-04', type: 'HealthCheck', specialist: 'Dr Costa', description: 'Routine health check.', healthCheckRating: 0 },
    ],
  },
  {
    id: '84c1f46b-c13f-40f3-b3f1-849012500002', name: 'Marta Bianchi', dateOfBirth: '1991-08-03', ssn: '030891-222B', gender: 'female', occupation: 'Engineer',
    entries: [
      { id: '84c1f46b-c13f-40f3-b3f1-849012500013', date: '2023-02-13', type: 'OccupationalHealthcare', specialist: 'Dr Neri', employerName: 'Example Ltd', diagnosisCodes: ['M51.2'], description: 'Back pain assessment.', sickLeave: { startDate: '2023-02-13', endDate: '2023-02-17' } },
    ],
  },
]

export default patients
