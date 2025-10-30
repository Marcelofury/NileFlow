export default function Analytics() {
  const topWorkflows = [
    { name: 'Weekly Report Generator', executions: 48, saved: '24.0 hrs' },
    { name: 'Leave Approval Flow', executions: 36, saved: '12.0 hrs' },
    { name: 'Invoice Processing', executions: 28, saved: '18.7 hrs' },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Analytics</h1>
        <p className="mt-1 text-sm text-gray-600">
          Track your automation performance and time savings
        </p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        <div className="bg-white shadow rounded-lg p-5">
          <p className="text-sm font-medium text-gray-500">Total Time Saved</p>
          <p className="mt-2 text-3xl font-semibold text-gray-900">156.5 hrs</p>
          <p className="mt-2 text-sm text-green-600">+12.3% from last month</p>
        </div>
        <div className="bg-white shadow rounded-lg p-5">
          <p className="text-sm font-medium text-gray-500">Total Workflows</p>
          <p className="mt-2 text-3xl font-semibold text-gray-900">15</p>
          <p className="mt-2 text-sm text-gray-600">12 active</p>
        </div>
        <div className="bg-white shadow rounded-lg p-5">
          <p className="text-sm font-medium text-gray-500">Total Executions</p>
          <p className="mt-2 text-3xl font-semibold text-gray-900">342</p>
          <p className="mt-2 text-sm text-green-600">Success rate: 94.2%</p>
        </div>
        <div className="bg-white shadow rounded-lg p-5">
          <p className="text-sm font-medium text-gray-500">Cost Savings</p>
          <p className="mt-2 text-3xl font-semibold text-gray-900">$3,130</p>
          <p className="mt-2 text-sm text-gray-600">Based on $20/hr</p>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Execution Trend */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Workflow Executions</h3>
          <div className="h-64 flex items-center justify-center text-gray-400">
            <p>Chart: Workflow executions over time</p>
          </div>
        </div>

        {/* Time Saved Trend */}
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Time Saved</h3>
          <div className="h-64 flex items-center justify-center text-gray-400">
            <p>Chart: Time saved over time</p>
          </div>
        </div>
      </div>

      {/* Top Workflows */}
      <div className="bg-white shadow rounded-lg p-6">
        <h3 className="text-lg font-medium text-gray-900 mb-4">Top Performing Workflows</h3>
        <div className="overflow-hidden">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                  Workflow
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                  Executions
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                  Time Saved
                </th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {topWorkflows.map((workflow, index) => (
                <tr key={index}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {workflow.name}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {workflow.executions}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {workflow.saved}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
