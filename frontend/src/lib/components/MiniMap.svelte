<script>
  export let journey = [];
  export let currentTopic = '';
  
  function formatTime(timestamp) {
    return new Date(timestamp).toLocaleTimeString([], { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  }
  
  function formatTopic(topic) {
    return topic.replace(/-/g, ' ')
                .replace(/\b\w/g, l => l.toUpperCase());
  }
  
  // Show last 7 nodes for compact view
  $: recentJourney = journey.slice(-7);
</script>

<div class="bg-white rounded-lg border border-gray-200 shadow-sm">
  <!-- Header -->
  <div class="p-4 border-b border-gray-100">
    <div class="flex items-center gap-2 mb-2">
      <span class="text-lg">🗺️</span>
      <h3 class="text-sm font-semibold text-gray-700">Your Journey</h3>
    </div>
    <div class="text-xs text-gray-500">
      {journey.length} node{journey.length !== 1 ? 's' : ''} explored
    </div>
  </div>
  
  <!-- Journey Path -->
  <div class="p-4">
    {#if recentJourney.length === 0}
      <div class="text-center text-gray-400 py-8">
        <div class="text-2xl mb-2">🌱</div>
        <div class="text-sm">Your journey starts here</div>
      </div>
    {:else}
      <div class="space-y-3">
        {#each recentJourney as node, index}
          <div class="flex items-center gap-3">
            <!-- Connection Line -->
            {#if index > 0}
              <div class="absolute left-6 w-px h-3 bg-gray-200 -mt-3"></div>
            {/if}
            
            <!-- Node Indicator -->
            <div class="flex-shrink-0 relative">
              <div class="w-3 h-3 rounded-full border-2 
                         {node.topic === currentTopic 
                           ? 'bg-rabbit-400 border-rabbit-500' 
                           : 'bg-white border-gray-300'}">
              </div>
            </div>
            
            <!-- Node Info -->
            <div class="flex-1 min-w-0">
              <div class="text-sm font-medium text-gray-900 truncate">
                {formatTopic(node.topic)}
              </div>
              <div class="text-xs text-gray-500">
                {formatTime(node.timestamp)}
              </div>
            </div>
            
            <!-- Current Indicator -->
            {#if node.topic === currentTopic}
              <div class="flex-shrink-0">
                <div class="px-2 py-1 bg-rabbit-100 text-rabbit-700 text-xs rounded-full font-medium">
                  Current
                </div>
              </div>
            {/if}
          </div>
        {/each}
      </div>
      
      <!-- Show More Indicator -->
      {#if journey.length > 7}
        <div class="mt-4 pt-3 border-t border-gray-100">
          <div class="text-xs text-gray-500 text-center">
            ... and {journey.length - 7} more node{journey.length - 7 !== 1 ? 's' : ''}
          </div>
        </div>
      {/if}
    {/if}
  </div>
  
  <!-- Actions -->
  <div class="p-4 border-t border-gray-100">
    <button class="w-full flex items-center justify-center gap-2 px-3 py-2 
                   text-sm text-rabbit-600 hover:text-rabbit-700 hover:bg-rabbit-50 
                   rounded-lg transition-colors duration-200">
      <span>🎯</span>
      <span>Surface (Return to Start)</span>
    </button>
  </div>
</div>

<!-- Journey Stats -->
{#if journey.length > 0}
  <div class="mt-4 bg-gray-50 rounded-lg border border-gray-200 p-4">
    <div class="text-xs font-semibold text-gray-600 mb-2">Session Stats</div>
    <div class="grid grid-cols-2 gap-4 text-center">
      <div>
        <div class="text-lg font-bold text-rabbit-600">{journey.length}</div>
        <div class="text-xs text-gray-500">Nodes</div>
      </div>
      <div>
        <div class="text-lg font-bold text-rabbit-600">
          {Math.round((Date.now() - journey[0].timestamp) / 60000)}m
        </div>
        <div class="text-xs text-gray-500">Time</div>
      </div>
    </div>
  </div>
{/if}