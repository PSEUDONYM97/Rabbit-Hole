<script>
  import { createEventDispatcher } from 'svelte';
  
  const dispatch = createEventDispatcher();
  export let value = 'fact';
  
  const modes = [
    { 
      key: 'fact', 
      label: 'Fact', 
      icon: '📊',
      description: 'Structured, bullet points, references'
    },
    { 
      key: 'story', 
      label: 'Story', 
      icon: '📖',
      description: 'Narrative with examples and characters'
    },
    { 
      key: 'build', 
      label: 'Build', 
      icon: '🔧',
      description: 'Step-by-step procedures and how-tos'
    }
  ];
  
  function selectMode(mode) {
    value = mode;
    dispatch('change', { mode });
  }
</script>

<div class="bg-white rounded-lg border border-gray-200 p-6 shadow-sm">
  <div class="mb-4">
    <label class="text-sm font-semibold text-gray-700">
      Content Mode
    </label>
    <p class="text-xs text-gray-500 mt-1">
      How would you like to learn this?
    </p>
  </div>
  
  <div class="space-y-2">
    {#each modes as mode}
      <button
        on:click={() => selectMode(mode.key)}
        class="w-full flex items-center gap-3 p-3 rounded-lg border transition-all duration-200
               {value === mode.key 
                 ? 'bg-rabbit-50 border-rabbit-300 text-rabbit-700' 
                 : 'bg-gray-50 border-gray-200 text-gray-600 hover:bg-gray-100 hover:border-gray-300'}"
      >
        <span class="text-lg">{mode.icon}</span>
        <div class="text-left flex-1">
          <div class="font-medium text-sm">{mode.label}</div>
          <div class="text-xs opacity-75">{mode.description}</div>
        </div>
        {#if value === mode.key}
          <div class="w-2 h-2 bg-rabbit-400 rounded-full"></div>
        {/if}
      </button>
    {/each}
  </div>
</div>