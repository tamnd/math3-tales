---
title: Đo góc giữa hai bản nhạc
form: 2
quote: "Theo cách tính của cậu bé kia thì chúng tôi không có mặt. Vậy xin phép thổi to hơn một chút."
by: "Ông trưởng ban kèn đồng, dưới cửa sổ"
---

Oliver mới có chiếc thước đo góc được ba tuần, mà cả làng đã chẳng còn mấy góc cho cậu đo. Cậu đo mái nhà thờ, đo một miếng pho mát, đo cả mũi giáo sư Abel, và giáo sư đã ngồi rất yên cho cậu đo. Chủ nhật ấy, cậu mang thước leo lên tầng hai nhà hát nhỏ ở quảng trường phía tây, nơi có một ô cửa sổ mở toang và ai đó đang chơi dương cầm.

Người ấy là cô Eleanor. Ngày trước cô vẫn đi biểu diễn, cho đến khi tai cô thính quá, trong khán phòng có nốt nào sai cô cũng nghe thấy, kể cả tiếng ho, và cô đành nghỉ. Trên bàn cô có hai bản nhạc ngắn, một bản cho giọng trầm, một bản cho giọng cao. Cô định cho hát cả hai cùng một lúc trong bữa tiệc mừng mùa gặt, nhưng cứ lo bản này sẽ lấn mất bản kia.

"Vậy thì cô cần biết góc giữa chúng," Oliver nói. "Hai thứ vướng nhau là vì chúng ngả về cùng một hướng." Nói rồi cậu áp thước lên hai bản nhạc.

| Oliver đo cái gì | Góc | Đó là góc của ai |
|---|---:|---|
| Góc của tờ thứ nhất | 90° | Của tờ giấy |
| Đuôi nốt nhạc và dòng kẻ bên dưới | 90° | Của nét mực |
| Tờ thứ nhất và tờ thứ hai | 35° | Của mặt bàn |
| Vẫn hai tờ ấy, sau một làn gió | 52° | Của gió |

![Hình 1. Oliver đo hai tờ nhạc. Góc đo được là góc của giấy, có người mở cửa sổ là góc đã khác.](figs/01-vi.svg)

Đo được bốn góc, mà chẳng góc nào là của bản nhạc. In hai bản ấy lên giấy tròn thì nhạc vẫn thế. Nhạc đâu có nằm trong giấy, nhạc ở trong không khí. Oliver cũng thử đo ở đấy rồi. Cậu trèo lên ghế, giơ thước lên trong lúc cô Eleanor đàn, nhưng tìm mãi không thấy cạnh nào để áp thước vào.

Alice không mang thước đo góc. Cô bé mang bút chì, và cô nhớ bài học đầu tiên về mũi tên: có số trong tay thì chẳng cần nhìn cũng tìm ra góc.

## Một góc vuông làm bằng số

Alice lật mặt sau một tờ quảng cáo hòa nhạc cũ, vẽ hai cặp mũi tên. Với mỗi cặp, cô nhân hai số thứ nhất với nhau, nhân hai số thứ hai với nhau, rồi cộng lại. Tổng ấy là **tích vô hướng** ở chương 1.

| Hai mũi tên | Nhân từng vị trí | Tổng | Góc trên giấy |
|---|---|---:|---:|
| (3; 1) và (1; 2) | 3 · 1 + 1 · 2 | 5 | 45° |
| (2; 1) và (−1; 2) | 2 · (−1) + 1 · 2 | 0 | 90° |

Cặp thứ hai vuông góc, và tổng các tích bằng $0$. Đó không phải chuyện tình cờ. Hãy nối hai đầu mũi tên lại. Ta được một tam giác, và cạnh thứ ba chính là mũi tên $\mathbf u-\mathbf v$. Ký hiệu $\|\mathbf u\|$ là độ dài của $\mathbf u$. Bình phương độ dài là một tổng các bình phương, nên ta bình phương $u_1-v_1$ và $u_2-v_2$ rồi cộng lại. Bình phương thứ nhất là $u_1^2-2u_1v_1+v_1^2$, bình phương thứ hai cũng có dạng ấy. Gom các bình phương lại thì được hai độ dài, còn các tích thì vào chung một dấu ngoặc:

$$\|\mathbf u-\mathbf v\|^2=\|\mathbf u\|^2+\|\mathbf v\|^2-2\,(u_1v_1+u_2v_2)$$

![Hình 2. Cùng một phép tính cho hai cặp mũi tên. Cạnh thứ ba chỉ theo đúng định lý Pythagoras khi tổng các tích bằng 0.](figs/02-vi.svg)

Với cặp thứ nhất, cạnh thứ ba là $(2;-1)$, và $5=10+5-2\cdot5$. Với cặp thứ hai, cạnh ấy là $(3;-1)$, và $10=5+5-0$.

Theo định lý Pythagoras thuận và đảo, góc là góc vuông khi và chỉ khi bình phương cạnh thứ ba bằng tổng bình phương hai cạnh kia, tức là khi và chỉ khi dấu ngoặc cuối cùng bằng $0$. Dấu ngoặc dương thì cạnh thứ ba ngắn hơn so với khi góc vuông, hai mũi tên ngả về phía nhau. Dấu ngoặc âm thì chúng ngả ra xa nhau. Muốn biết góc bao nhiêu độ, ta chia tổng cho hai độ dài, như ở chương 1. Kết quả là **côsin** của góc, bấm máy tính là đổi lại được ra độ: $1$ ứng với $0°$, $0$ ứng với $90°$, còn $-1$ ứng với $180°$. Cặp thứ nhất cho $5/(\sqrt{10}\cdot\sqrt5)\approx0{,}707$, đúng là côsin của $45°$.

Quy tắc này không cần mắt, cũng không cần thấy góc. Chỉ cần hai bộ có số lượng số bằng nhau, còn mỗi bộ có bao nhiêu số thì tùy.

## Tám lần ghi của hai chiếc âm thoa

Cô Eleanor có hai chiếc âm thoa, một chiếc kêu trầm, một chiếc kêu bổng. Gõ vào âm thoa thì hai nhánh rung qua rung lại, đẩy không khí, và không khí đẩy vào tai ta. Trong lúc chiếc trầm rung trọn một vòng thì chiếc bổng rung được hai vòng. Alice chọn tám thời điểm cách đều nhau, mỗi thời điểm ghi lại nhánh âm thoa đang lệch khỏi chỗ đứng yên bao nhiêu, và coi chỗ lệch xa nhất là $1$. Một nhánh rung như thế vẽ nên một đường lượn sóng đều đặn, chính là đường hình sin trong lượng giác. Ta chỉ cần độ cao của đường ấy: khi đi được nửa thời gian từ lúc đứng yên đến lúc lệch xa nhất, độ cao là $\sqrt{1/2}$, khoảng $0{,}71$.

| Thời điểm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Âm trầm | 0 | 0,71 | 1 | 0,71 | 0 | −0,71 | −1 | −0,71 | |
| Âm bổng | 0 | 1 | 0 | −1 | 0 | 1 | 0 | −1 | |
| Tích | 0 | 0,71 | 0 | −0,71 | 0 | −0,71 | 0 | 0,71 | **0** |

![Hình 3. Một vòng rung của âm trầm và hai vòng rung của âm bổng, cùng tám lần ghi của mỗi âm.](figs/03-vi.svg)

Một bộ tám số là một mũi tên trong không gian tám chiều. Không ai vẽ được không gian ấy, nhưng phép tính với cạnh thứ ba thì vẫn làm được, chỉ dài hơn: trong ngoặc có tám tích thay vì hai. Dấu ngoặc bằng $0$, vậy hai âm vuông góc với nhau. Khi chẳng có góc nào để nhìn mà tổng ấy vẫn bằng $0$, người ta hay dùng chữ **trực giao**. Trực giao và vuông góc là một.

Nhưng giữa hai lần ghi, âm thoa đâu có dừng. Alice ghi mười sáu lần, rồi nghĩ tới một nghìn lần. Nếu nhân mỗi tích với quãng thời gian ngắn từ lần ghi này đến lần ghi sau, tổng sẽ tiến dần đến một diện tích, là phần nằm giữa đường cong của các tích và đường kẻ giữa. Phần nằm dưới đường kẻ tính là âm. Tổng lấy trên mọi thời điểm như thế là một **tích phân**:

$$\langle f,g\rangle=\int_0^{2\pi}f(t)\,g(t)\,dt$$

Đọc là: tích phân từ $0$ đến $2\pi$ của $f$ nhân $g$. Ở đây $f(t)$ và $g(t)$ là độ lệch của hai âm tại thời điểm $t$, còn $dt$ là quãng thời gian ngắn đi kèm mỗi tích. Đơn vị thời gian thì ta được tự chọn. Ta chọn sao cho âm trầm rung hết một vòng trong thời gian $2\pi$, bằng quãng đường đi hết một vòng tròn bán kính $1$. Khi ấy độ lệch của âm trầm là sin của $t$, của âm bổng là sin của $2t$.

![Hình 4. Tích của hai âm tại mọi thời điểm. Hai phần diện tích phía trên bằng hai phần phía dưới.](figs/04-vi.svg)

Các diện tích bù hết cho nhau là có lý do. Ở phần tư thứ hai của vòng rung, âm trầm lùi lại qua đúng những vị trí vừa đi, còn âm bổng thì lệch về phía ngược lại, cứ xem thời điểm 2 và 4 trong bảng thì thấy. Vậy mỗi tích của phần tư thứ nhất đều quay lại với dấu trừ. Sang nửa vòng sau thì đổi vai: âm trầm làm ngược lại, ở phía bên kia chỗ đứng yên, còn âm bổng làm lại từ đầu. Thế là mọi dấu của nửa đầu đều đảo, và bốn phần diện tích lần lượt là dương, âm, âm, dương.

## Ban nhạc không có thật

Oliver thích lắm. Đã có quy tắc biến hai bản nhạc thành một con số thì cậu cũng nghĩ ra được một quy tắc nhanh hơn. Quy tắc của cậu là nhân hai số ghi đầu tiên với nhau, bỏ hết phần còn lại, rồi đi uống trà.

Thật không may cho quy tắc ấy, đúng lúc đó ban kèn đồng của làng rẽ vào quảng trường. Bản hành khúc của họ mở đầu bằng một nhịp nghỉ, số ghi được là $0;5;5;5$. Oliver nhân ban kèn với chính ban kèn, được $0\cdot0=0$. Độ dài là căn bậc hai của tích ấy, vậy ban kèn có độ dài $0$, và theo quy tắc của cậu thì ngoài quảng trường chẳng có ai. Cái "chẳng có ai" ấy đi qua dưới cửa sổ mất mấy phút liền.

![Hình 5. Quy tắc của Oliver chỉ nghe nhịp đầu. Cả một ban kèn đồng có độ dài bằng 0.](figs/05-vi.svg)

::: {.verse}
**Ban nhạc không có thật**

| Ban kèn đi qua phố,
| Trống giục, kèn vang trời.
| Cậu làm xong phép tính:
| "Ngoài đường không một người!"
|
| Nhịp đầu là nhịp nghỉ,
| 0 nhân 0 là 0.
| Số 0 ấy nện trống,
| Vang từ tây sang đông.
|
| Muốn biết ai có mặt,
| Phải nghe hết cả bài.
| Chỉ được ghi số 0
| Khi phố chẳng còn ai.
:::

Quy tắc nào muốn cho ta độ dài và góc thì phải giữ ba lời hứa. Quy tắc giữ đủ ba lời hứa gọi là **tích trong**. Giá trị của tích trong với $\mathbf u$ và $\mathbf v$ viết là $\langle\mathbf u,\mathbf v\rangle$, như ta vừa viết cho hai âm thoa. Nhiều giáo trình gọi luôn tích trong là "tích vô hướng". Trong truyện này, tích vô hướng là tên của một tích trong cụ thể: nhân từng vị trí rồi cộng.

| Lời hứa | Nói bằng lời | Vì sao cần |
|---|---|---|
| Đối xứng | Đổi chỗ hai vật, con số vẫn thế | Bắt đầu đo góc từ vật nào cũng được |
| Tuyến tính | Âm mạnh gấp đôi thì số gấp đôi, hai âm cộng lại thì hai số cộng lại | Có thể hỏi một hợp âm từng phần một |
| Xác định dương | Một vật với chính nó luôn cho số lớn hơn 0, trừ khi vật ấy bằng 0 ở mọi vị trí | Căn bậc hai của số ấy là độ dài |

Có tích trong rồi thì độ dài là $\|\mathbf v\|=\sqrt{\langle\mathbf v,\mathbf v\rangle}$, khoảng cách là độ dài của $\mathbf u-\mathbf v$, còn côsin của góc là $\langle\mathbf u,\mathbf v\rangle$ chia cho hai độ dài.

Vẫn còn một chỗ đáng lo. Côsin không bao giờ lớn hơn $1$ hay nhỏ hơn $-1$. Nếu phép chia cho ra $1{,}3$ thì chẳng có góc nào cả. Alice vẽ cái bóng của $\mathbf v$ trên đường thẳng của $\mathbf u$. Cái bóng là một bội số $c\,\mathbf u$, còn phần còn lại $\mathbf v-c\,\mathbf u$ thì vuông góc với $\mathbf u$. Vậy theo Pythagoras, bình phương cái bóng cộng bình phương phần còn lại bằng $\|\mathbf v\|^2$. Bình phương thì không âm, nên cái bóng không bao giờ dài hơn $\mathbf v$.

Cái bóng dài bao nhiêu? Phần còn lại vuông góc với $\mathbf u$ nghĩa là $\langle\mathbf u,\mathbf v\rangle-c\,\langle\mathbf u,\mathbf u\rangle=0$. Vậy $c$ bằng $\langle\mathbf u,\mathbf v\rangle/\|\mathbf u\|^2$, và $c\,\mathbf u$ dài $|\langle\mathbf u,\mathbf v\rangle|/\|\mathbf u\|$. Số này không vượt quá $\|\mathbf v\|$. Nhân cả hai vế với $\|\mathbf u\|$:

$$|\langle\mathbf u,\mathbf v\rangle|\le\|\mathbf u\|\,\|\mathbf v\|$$

![Hình 6. Bóng của mũi tên có dài lắm cũng chỉ bằng chính mũi tên. Bất đẳng thức chỉ nói có thế.](figs/06-vi.svg)

Với cặp mũi tên đầu tiên của Alice, điều này nói rằng $5$ không vượt quá $7{,}07$. Đó là **bất đẳng thức Cauchy-Schwarz**, sách phổ thông ở ta quen gọi là bất đẳng thức Bunyakovsky. Lý lẽ trên chỉ dùng ba lời hứa, nên với tích trong nào cũng vậy, hai vật khác $0$ luôn có một góc.

## Vuông góc theo ai?

Quy tắc tốt không chỉ có một. Giả sử trong hai số ghi được, số thứ nhất ứng với $2$ giây, số thứ hai ứng với $3$ giây. Vậy thì tích thứ nhất nên được tính hai lần, tích thứ hai nên được tính ba lần. Hai số $2$ và $3$ ấy gọi là **trọng số**. Lấy $(1;1)$ và $(3;-2)$. Tính đều nhau thì tổng là $3-2=1$. Tính theo trọng số $2$ và $3$ thì tổng là $6-6=0$. Vẫn hai bộ số ấy, theo quy tắc này thì trực giao, theo quy tắc kia thì không. Cho nên nói "vuông góc" thì cũng nên nói rõ theo quy tắc nào. Chỉ có điều trọng số phải dương. Nếu có một nhịp mang trọng số $0$ thì tiếng trống chỉ gõ đúng vào nhịp ấy sẽ có độ dài $0$, và biến mất như ban kèn dưới quy tắc của Oliver.

Lấy tích phân làm quy tắc, Alice đo được cái mà thước của Oliver không đo được. Cô coi âm trầm là cạnh thứ nhất của góc, rồi đem các âm khác ra so.

Trước hết cô cần tích trong của âm trầm với chính nó. Lấy một lần ghi và lần ghi sau đó một phần tư vòng rung, bình phương cả hai: $0^2+1^2=1$, còn $0{,}71^2+0{,}71^2$ cũng là $1$, chỉ lệch chút ít do làm tròn. Ở thời điểm nào cũng vậy. Hai bình phương gộp lại được $1$, nên trung bình mỗi bình phương là $\tfrac12$, nhân với thời gian $2\pi$ thì được $\pi$. Âm bổng nhân với chính âm bổng cũng cho $\pi$.

Giờ cho cả hai âm thoa cùng kêu. Tích trong của âm trầm với âm chung ấy là $\pi+0$, còn âm chung với chính âm chung cho $\pi+0+0+\pi=2\pi$. Vậy côsin là $\pi/(\sqrt\pi\cdot\sqrt{2\pi})=1/\sqrt2\approx0{,}707$. Lại là $45°$, như ở cặp mũi tên đầu tiên.

![Hình 7. Góc giữa các âm, tính từ âm trầm. Hai âm thoa cùng kêu thì nằm đúng ở giữa, tại 45 độ.](figs/07-vi.svg)

## Hỏi hợp âm một câu

Cô Eleanor bảo Oliver nhắm mắt lại. Cô tạo ra một âm thanh gồm $3$ phần âm trầm và $5$ phần âm bổng, còn Alice ghi lại thành bộ số $s$. Trong tay chỉ có bộ số của cả hai âm trộn lẫn, làm sao tìm lại được số $3$? Alice hỏi $s$ một câu thôi: lấy tích trong của $s$ với âm trầm. Nhờ tính tuyến tính, câu trả lời có hai phần,

$$\langle s,\text{trầm}\rangle=3\,\langle\text{trầm},\text{trầm}\rangle+5\,\langle\text{bổng},\text{trầm}\rangle$$

và phần sau bằng $0$ vì hai âm trực giao. Âm bổng có to đến đâu cũng không chen vào được tiếng nào. Câu trả lời là $3\pi$. Chia cho $\langle\text{trầm},\text{trầm}\rangle=\pi$ thì được $3$. Đem câu ấy hỏi với âm bổng, cũng chia cho $\pi$, thì được $5$.

![Hình 8. Phía trên, hai âm trực giao nên hỏi âm nào chỉ âm ấy trả lời. Phía dưới, âm thứ hai ngả về âm thứ nhất nên câu trả lời sai.](figs/08-vi.svg)

Khi các phần không trực giao, cách này hỏng. Trộn $1$ phần âm trầm với $1$ phần "cả hai cùng kêu", tức là âm nằm ở $45°$. Hỏi âm trầm thì lần này được $2$ chứ không phải $1$, vì âm nằm nghiêng kia cũng trả lời theo.

## Con đường đã đi

![Hình 9. Từ hai bộ số đến một góc, rồi từ góc vuông đến từng phần của hợp âm.](figs/09-vi.svg)

Cô Eleanor lấy bộ số của hai bản nhạc, nhân từng cặp, cộng hết lại, và được $0$. Vậy cái góc mà Oliver trèo lên ghế để tìm là $90°$. Hai bản hát chung có hay không thì góc không nói được. Góc chỉ cho biết không bản nào có phần đi theo hướng của bản kia, nên từ tiếng hát chung vẫn tìm lại được trọn vẹn từng bản. Cô chỉ cần biết có thế, và cô ghi cả hai vào chương trình.

::: {.verse}
**Hỏi trầm, hỏi bổng**

| Hai âm vuông góc với nhau,
| Hỏi trầm, bổng có nói đâu nửa lời.
| Ngả vào nhau một chút thôi,
| Hỏi ai cũng thấy cả đôi ùa vào.
:::

Trên đường về, hai bạn nghe tiếng nước bắn tung trong sân nhà bác thợ xây William. Một tấm ván dài năm mét vừa rơi xuống ao vịt. Chỗ bắc ván bác đã đo bằng hai chiếc thước mới, chiếc nào cũng có giấy chứng nhận dài đúng một mét. Thế thì vì sao tấm ván lại hụt?

## Bí mật toán học

> Một **tích trong** cho mỗi cặp vector của một không gian một số thực $\langle\mathbf u,\mathbf v\rangle$, theo ba quy tắc sau với mọi $\mathbf u,\mathbf v,\mathbf w$ và mọi số $a,b$:
>
> **Đối xứng:** $\langle\mathbf u,\mathbf v\rangle=\langle\mathbf v,\mathbf u\rangle$.
>
> **Tuyến tính:** $\langle a\mathbf u+b\mathbf v,\mathbf w\rangle=a\langle\mathbf u,\mathbf w\rangle+b\langle\mathbf v,\mathbf w\rangle$.
>
> **Xác định dương:** $\langle\mathbf v,\mathbf v\rangle>0$ khi $\mathbf v\ne\mathbf 0$.
>
> **Độ dài và góc:** $\|\mathbf v\|=\sqrt{\langle\mathbf v,\mathbf v\rangle}$ và $\cos\theta=\dfrac{\langle\mathbf u,\mathbf v\rangle}{\|\mathbf u\|\,\|\mathbf v\|}$ với $\mathbf u,\mathbf v\ne\mathbf 0$.
>
> **Trực giao:** $\langle\mathbf u,\mathbf v\rangle=0$. Ta viết $\mathbf u\perp\mathbf v$.
>
> **Cauchy-Schwarz:** $|\langle\mathbf u,\mathbf v\rangle|\le\|\mathbf u\|\,\|\mathbf v\|$.

Trong hai dấu ngoặc nhọn là hai vật được đem ra so, kết quả là một con số. Hai vạch đứng đôi chỉ độ dài, chữ $\theta$ (đọc là tê-ta) là góc, còn $\mathbf 0$ là vector gồm toàn số $0$. Tích vô hướng và tích phân là hai ví dụ, một bên $\mathbf u,\mathbf v$ là bộ số, một bên $\mathbf u,\mathbf v$ là hàm số.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng các tích | Cạnh thứ ba của tam giác | Tìm góc từ hai bộ số |
| Âm thanh là vector | Tám lần ghi của một âm thoa | Dùng độ dài và góc cho âm thanh |
| Tích phân | Phần trên và phần dưới đường kẻ bằng nhau | Dùng mọi thời điểm của âm |
| Ba lời hứa | Quy tắc chịu nghe ban kèn đến hết bài | Biết quy tắc nào cho độ dài và góc |
| Cauchy-Schwarz | Cái bóng không dài hơn mũi tên | Chắc chắn rằng có góc |
| Các phần trực giao | Hỏi một câu, một người đáp | Tách một hợp âm |

## Thử nghĩ xem

1. Một âm thoa trầm thứ hai được gõ muộn hơn chiếc thứ nhất một phần tư vòng rung. Tám lần ghi của chiếc này là 1; 0,71; 0; −0,71; −1; −0,71; 0; 0,71. Chiếc này có trực giao với chiếc thứ nhất không? Vậy "trực giao" có phải là "khác cao độ" không?
2. Oliver đưa ra quy tắc mới: $u_1v_1-u_2v_2$. Quy tắc ấy phạm lời hứa nào? Hãy thử $(1;1)$ với chính nó.
3. Âm thanh $s$ có $\langle s,\text{trầm}\rangle=4\pi$ và $\langle s,\text{bổng}\rangle=-2\pi$, và chỉ gồm hai âm ấy. Hỏi $s$ là gì?

::: {.answers}
**Lời giải.** 1. Có, tổng các tích bằng $0$. Nhưng hai chiếc âm thoa cùng một cao độ. Vậy "trực giao" không có nghĩa là "khác cao độ", mà chỉ có nghĩa là tổng các tích bằng $0$. 2. Lời hứa xác định dương. Nhân $(1;1)$ với chính $(1;1)$ thì được $1-1=0$, dù mũi tên khác $\mathbf 0$. Với $(0;1)$ còn được $-1$. 3. Chia mỗi câu trả lời cho $\pi$: $s=4\,\text{trầm}-2\,\text{bổng}$. Dấu trừ nghĩa là âm thoa bổng bắt đầu rung về phía ngược lại.
:::

## Ghi chú lịch sử

**Chiếc dương cầm biết nói "a".** Hermann von Helmholtz kể thí nghiệm này trong cuốn sách về cảm giác âm thanh. Nhấc bộ chặn tiếng của dương cầm lên cho mọi dây được rung tự do, rồi hát thật to nguyên âm "a" theo một nốt. Các dây sẽ đáp lại đúng nguyên âm ấy. Mỗi dây chỉ rung theo những phần hợp với mình trong giọng hát, và tất cả góp lại thành chữ "a". Alice hỏi hợp âm bằng một tổng các tích. Dây đàn cũng hỏi một câu như thế, bằng chính sự rung của mình.

*Nguồn: H. Helmholtz, "On the Sensations of Tone", bản tiếng Anh của A. J. Ellis.*

**Một chữ của những góc nhìn thấy được.** Trong tiếng Anh, chữ "orthogonal" ban đầu chỉ những góc nhìn thấy được: năm 1571, một cuốn sách của Thomas Digges kể tên ba loại góc là "Orthogonall", "Obtuse" và "Acute", tức là vuông, tù và nhọn. Với hàm số thì chữ ấy trẻ hơn nhiều. Nhà toán học Maxime Bôcher kể rằng Felix Klein là người đầu tiên dùng chữ ấy như vậy, trong các bài giảng ở Göttingen mùa hè năm 1889. Từ năm 1571 đến năm 1889, góc đã biến mất mà chữ "vuông góc" vẫn còn.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ cái O, MacTutor, Đại học St Andrews.*
