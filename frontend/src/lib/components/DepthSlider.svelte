<script>
  import { createEventDispatcher } from 'svelte';
  
  const dispatch = createEventDispatcher();
  export let value = 'middle-school';
  
  const depths = [
    { key: 'elementary', label: '5yo', description: 'Simple, playful explanations' },
    { key: 'middle_school', label: 'Middle', description: 'Clear concepts with examples' },
    { key: 'high_school', label: 'High School', description: 'Detailed with some complexity' },
    { key: 'undergrad', label: 'Undergrad', description: 'Academic depth and rigor' },
    { key: 'phd', label: 'PhD', description: 'Expert-level technical detail' }
  ];
  
  let currentIndex = depths.findIndex(d => d.key === value);
  if (currentIndex === -1) currentIndex = 1; // Default to middle school
  
  function handleSliderChange(event) {
    const newIndex = parseInt(event.target.value);
    currentIndex = newIndex;
    value = depths[newIndex].key;
    dispatch('change', { depth: value });
  }
  
  $: currentDepth = depths[currentIndex] || depths[1]; // Fallback to middle school
</script>

<div class="bg-white rounded-lg border border-gray-200 p-6 shadow-sm">
  <div class="mb-4">
    <label class="flex items-center gap-3 text-sm font-semibold text-gray-700">
      <span class="text-lg">🎛️</span>
      Depth Control
    </label>
    <p class="text-xs text-gray-500 mt-1">{currentDepth.description}</p>
  </div>
  
  <!-- Slider -->
  <div class="relative mb-4">
    <input
      type="range"
      min="0"
      max={depths.length - 1}
      bind:value={currentIndex}
      on:input={handleSliderChange}
      class="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer slider"
    />
    
    <!-- Depth Labels -->
    <div class="flex justify-between mt-2 px-1">
      {#each depths as depth, index}
        <button
          class="text-xs px-2 py-1 rounded transition-colors duration-200
                 {index === currentIndex 
                   ? 'bg-rabbit-100 text-rabbit-700 font-semibold' 
                   : 'text-gray-500 hover:text-gray-700'}"
          on:click={() => {
            currentIndex = index;
            value = depth.key;
            dispatch('change', { depth: value });
          }}
        >
          {depth.label}
        </button>
      {/each}
    </div>
  </div>
  
  <!-- Current Depth Display -->
  <div class="text-center">
    <div class="inline-flex items-center gap-2 px-3 py-1 bg-rabbit-50 border border-rabbit-200 rounded-full">
      <div class="w-2 h-2 bg-rabbit-400 rounded-full animate-pulse"></div>
      <span class="text-sm font-medium text-rabbit-700">
        Currently: {currentDepth.label}
      </span>
    </div>
  </div>
</div>

<style>
  .slider::-webkit-slider-thumb {
    appearance: none;
    height: 20px;
    width: 20px;
    border-radius: 50%;
    background: theme('colors.rabbit.500');
    cursor: pointer;
    border: 2px solid theme('colors.white');
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    transition: all 0.2s ease;
  }
  
  .slider::-webkit-slider-thumb:hover {
    background: theme('colors.rabbit.600');
    transform: scale(1.1);
  }
  
  .slider::-moz-range-thumb {
    height: 20px;
    width: 20px;
    border-radius: 50%;
    background: theme('colors.rabbit.500');
    cursor: pointer;
    border: 2px solid theme('colors.white');
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  }
</style>