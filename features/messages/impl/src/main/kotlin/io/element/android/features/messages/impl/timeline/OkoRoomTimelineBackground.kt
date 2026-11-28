/*
 * SPDX-License-Identifier: AGPL-3.0-only
 */

package io.element.android.features.messages.impl.timeline

import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.runtime.Composable
import io.element.android.features.messages.impl.timeline.model.TimelineItem
import io.element.android.features.messages.impl.timeline.model.event.TimelineItemStateContent
import io.element.android.features.messages.impl.timeline.model.virtual.TimelineItemDaySeparatorModel
import io.element.android.features.messages.impl.timeline.model.virtual.TimelineItemReadMarkerModel
import io.element.android.libraries.matrix.api.timeline.Timeline
import io.element.android.oko.wallpaper.OkoTimelineBackground

@Composable
internal fun BoxScope.OkoRoomTimelineBackground(state: TimelineState, listState: LazyListState) {
    OkoTimelineBackground(
        enabled = state.timelineMode == Timeline.Mode.Live || state.timelineMode is Timeline.Mode.FocusedOnEvent,
        listState = listState,
        isServiceRow = { index ->
            when (val item = state.timelineItems.getOrNull(index)) {
                is TimelineItem.Event -> item.content is TimelineItemStateContent
                is TimelineItem.GroupedEvents -> true
                is TimelineItem.Virtual -> item.model is TimelineItemDaySeparatorModel || item.model == TimelineItemReadMarkerModel
                null -> false
            }
        },
    )
}
