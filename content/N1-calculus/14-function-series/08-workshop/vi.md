---
title: Xưởng vào ngày quét dọn
form: 2
quote: "Ai tì tay lên bàn này là mang một mẩu thung lũng về nhà trên khuỷu áo."
by: "Tấm biển treo trên bàn của bác Vessolm"
---

Mỗi năm một lần, bác Vessolm quét xưởng. Việc này mất cả ngày, vì dưới lớp bụi thạch cao bao giờ cũng có những thứ bác tìm từ lần quét trước. Năm nay là một cây bút chì, một cây thước, một tờ giấy kẻ ô và bốn tấm ván nhỏ không ai dán nhãn. Bác bày hết lên bàn rồi đi kiếm cái hót rác to hơn. Trong lúc chờ bác về, mọi thứ trên bàn là của bạn.

## Phòng thí nghiệm

### 1. Bốn tấm ván không nhãn

Trên mỗi tấm ván, tối nào mô hình cũng thay đổi. Độ cao của ngày $n$ được ghi dưới đây, tính bằng mét, và $x$ cũng tính bằng mét.

- Vách đá: $x^n$, với $x$ từ 0 đến 1. Bản vẽ bằng 0 trước mép và bằng 1 tại mép.
- Hẻm núi: $\sqrt{x^2+\frac1{n^2}}$, với $x$ từ $-1$ đến 1. Bản vẽ là $|x|$.
- Chuột chũi: $\frac{nx}{1+n^2x^2}$, với $x$ từ 0 đến 1. Bản vẽ là 0.
- Ván ngắn: $x^n$, với $x$ từ 0 đến 0,9. Bản vẽ là 0.

Khe hở so với bản vẽ phải nhỏ hơn 0,1 mét *ở mọi chỗ*, vào ngày bạn nêu và mọi ngày sau đó. Bạn nêu ngày: 1, 10, 100 hoặc 1000. Sau đó Alice đi tìm một chỗ đến muộn. Trong hình là ngày 1, 3 và 10, bản vẽ là đường đứt nét.

::: {.play #late-place}
![](figs/01-vi.svg)

**Trong bốn tấm ván, tấm nào có ngày dùng được?** Hãy viết ra bốn chữ "có" hoặc "không". Rồi chọn một tấm ván, một ngày, và cho Alice đi tìm.

Trên giấy thì đây là trò chơi cho hai người. Một người nêu tấm ván và ngày. Người kia tìm một chỗ mà vào ngày ấy khe hở vẫn từ 0,1 mét trở lên. Tìm được thì ngày ấy bị loại, và người thứ nhất được nêu một ngày muộn hơn.
:::

Đây là những chỗ Alice tìm ra, kèm khe hở ở đó tính bằng mét. Ngày nào dùng được thì in đậm.

| Tấm ván | Alice nhìn vào | Ngày 1 | Ngày 10 | Ngày 100 | Ngày 1000 |
|---|---|---:|---:|---:|---:|
| Vách đá | chỗ có độ cao $\frac12$ | 0,5 | 0,5 | 0,5 | 0,5 |
| Hẻm núi | $x=0$ | 1 | 0,1 | **0,01** | **0,001** |
| Chuột chũi | $x=\frac1n$ | 0,5 | 0,5 | 0,5 | 0,5 |
| Ván ngắn | $x=0{,}9$ | 0,9 | 0,349 | **0,00003** | **0** |

Số 0 cuối cùng là số đã làm tròn. Ở hẻm núi, ngày 10 trượt trong gang tấc: khe hở ở đáy đúng bằng 0,1, mà ta cần nhỏ hơn 0,1. Ngày 11 thì được. Với ván ngắn, ngày đầu tiên dùng được là ngày 22. Sau một ngày dùng được thì ngày nào cũng dùng được, vì khe hở lớn nhất, $\frac1n$ ở hẻm núi và $0{,}9^n$ ở ván ngắn, chỉ có hẹp lại.

Ở vách đá, Alice cần một chỗ nằm trước mép mà vẫn cao đến một nửa. Ngày nào cũng có chỗ như thế: ngày 1 là 0,5, ngày 10 khoảng 0,933, ngày 100 là 0,9931 và ngày 1000 là 0,99931. Bạn nêu ngày muộn hơn thì Alice chỉ việc đi sang phải thêm một chút. Hai thứ tự khác nhau là ở chỗ ấy. Nếu *Alice* phải nêu chỗ trước thì bạn thắng trên cả bốn tấm, vì mỗi chỗ đều có ngày của mình. Nếu *bạn* phải nêu ngày trước thì bạn chỉ thắng trên hai tấm.

### 2. Đường cong từ những sợi chỉ thẳng

Bạn cần giấy kẻ ô, thước và bút chì. Vẽ ba tay cầm: $A$ ở 0 xentimét sang phải và 12 lên trên, $B$ ở 6 và 0, $C$ ở 12 và 12. Nối $A$ với $B$, $B$ với $C$. Giờ chọn một phần, chẳng hạn một phần tư. Đi một phần tư đường từ $A$ đến $B$ rồi chấm một chấm, đi một phần tư đường từ $B$ đến $C$ rồi chấm một chấm. Nối hai chấm ấy, và trên đoạn mới lại đi một phần tư đường. Chấm cuối cùng này thuộc về đường cong.

![Hình 1. Ba tay cầm và các điểm ứng với một phần tư, một phần hai, ba phần tư. Ba đoạn thẳng đều chạm vào đường cong, và đoạn nào làm theo cách này cũng thế.](figs/02-vi.svg)

| Phần đường | Sang phải (cm) | Lên trên (cm) |
|---:|---:|---:|
| $\frac14$ | 3 | 7,5 |
| $\frac12$ | 6 | 6 |
| $\frac34$ | 9 | 7,5 |

Bạn làm thêm vài phần nữa thì chỉ riêng các đoạn thẳng đã để lộ đường cong, chưa cần vẽ. Rồi bạn đoán xem: nếu đẩy tay cầm $B$ lên 4 xentimét thì điểm thấp nhất đi đâu?

Từ 6 lên 8. Đường cong chỉ theo một nửa quãng, vì ở giữa, tay cầm $B$ có trọng số $\frac12$, còn $A$ và $C$ mỗi cái $\frac14$. Nếu tay cầm giữa thấp hơn hai cái kia, đường cong không bao giờ chạm tới tay cầm ấy.

### 3. Ngọn đồi trên giấy kẻ ô

Đây là ngọn đồi không chỗ nào trơn, cỡ để bàn. Vẽ một đoạn thẳng dài 16 xentimét. Lấy điểm giữa, đi lên một nửa bề ngang, tức là 8. Nối lại. Giờ mỗi nửa có bề ngang 8 xentimét: từ điểm giữa của đoạn đang có, đi lên 4. Lượt sau lên 2, rồi lên 1. Sau bốn lượt, phía trên 17 vạch có những độ cao dưới đây, và bạn có thể so với hình mình vẽ:

| Vạch | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Độ cao (cm) | 0 | 4 | 6 | 8 | 8 | 10 | 10 | 10 | 8 |

Nửa bên phải là hình soi gương. Bây giờ đặt một sợi chỉ dọc theo đường gấp khúc rồi đo. Sau mỗi lượt đều đo như thế, và đếm luôn số ô nằm dưới đường.

![Hình 2. Ngọn đồi sau bốn lượt trên giấy kẻ ô. Các đường xám là những lượt trước.](figs/03-vi.svg)

| Lượt | Độ dài đường (cm) | Diện tích phía dưới (cm²) |
|---:|---:|---:|
| 1 | 22,6 | 64 |
| 2 | 25,9 | 96 |
| 3 | 29,6 | 112 |
| 4 | 32,1 | 120 |

Diện tích về đích rất nhanh. Mỗi lượt đặt lên mỗi đoạn một tam giác, nhiều gấp đôi lượt trước, nhưng rộng một nửa và cao một nửa. Vậy lượt sau thêm được một nửa lượt trước: 64, 32, 16, 8, và tổng là 128. Đó là cân từng lớp một, việc mà ngày chung cho phép. Độ dài thì không về đích. Lượt nào nó cũng dài thêm, và nó vượt qua mọi con số; điều này ở đây ta chỉ kể lại chứ không chứng minh. Ngày chung bảo đảm rằng các độ cao tiến về bản vẽ. Còn đường đi qua ngọn đồi dài bao nhiêu thì ngày chung không cho biết.

## Câu đố

Câu 7 là câu khó. Đến câu ấy, bạn nên lau bàn cho sạch và cứ thong thả.

1. Mô hình nào dưới đây hội tụ đều, nghĩa là khe hở cho phép hẹp đến đâu cũng có ngày chung? (a) $\frac{x^n}n$ trên ván từ 0 đến 1. (b) $\big(\frac x2\big)^n$ trên ván từ 0 đến 1. (c) $\big(\frac x2\big)^n$ trên ván từ 0 đến 2, không kể mép 2.
2. Những lớp nào dưới đây có ngân sách có tổng? (a) $\frac{\cos(kx)}{k^2}$ với mọi $x$. (b) $\frac{x^k}k$ với $x$ từ 0 đến 1. (c) $\frac{x^k}{k!}$ với $x$ từ 0 đến 10, trong đó $k!=1\cdot2\cdot3\cdots k$.
3. Một cái lều đất sét có chân từ 0 đến $\frac1n$ mét và cao $h$ xentimét, nên nặng $\frac h{2n}$ kilôgam. Hãy chọn độ cao $h$ cho từng ngày $n$ sao cho cân nặng tiến về 0 mà vẫn không có ngày chung.
4. Trong khi mô hình thay đổi, một con ốc sên bò. Ngày $n$ ốc ở chỗ $x_n$, và các chỗ này tiến về $c$. Các mô hình không có bước nhảy và có ngày chung. Độ cao của ốc có tiến về độ cao của bản vẽ tại $c$ không? Còn trên tấm ván của chuột chũi, nếu ngày $n$ ốc ở chỗ $\frac1n$ thì sao?
5. Ngọn đồi của Truyện 14.6 cao bao nhiêu tại chỗ $\frac15$? Hãy viết ra bốn lớp đầu và tìm quy luật.
6. Ngày $n$, một tấm ván từ 0 đến 1 có độ cao $x^n(1-x)$. Không dùng độ dốc, hãy chứng tỏ rằng không chỗ nào cao quá $\frac1{n+1}$. Gợi ý: $(1-x)(1+x+x^2+\cdots+x^n)$.
7. Trong Truyện 14.7, tấm ván có hai mép. Bây giờ cho ván là cả đường thẳng, hai phía đều không có mép. Một dãy đa thức hội tụ đều trên đó. Chứng tỏ rằng bản vẽ lại là một đa thức. Gợi ý: lấy hai mô hình mà ở mọi chỗ đều cách bản vẽ chưa đến 1 mét. Hiệu của chúng là loại hàm số gì, và lớn được đến đâu?

::: {.answers}
**Lời giải.**

1. (a) Có. Bản vẽ là $0$ và khe hở không quá $\frac1n$. (b) Có, khe hở không quá $\frac1{2^n}$. (c) Không. Đây là vách đá kéo dài gấp đôi: ngày nào cũng có một chỗ gần $2$ mà độ cao là $\frac12$.
2. (a) Có, $\frac1{k^2}$ có tổng. (b) Không. Ngân sách là $\frac1k$, mà $1+\frac12+\frac13+\cdots$ không có tổng. Tại $x=1$ thì chính các lớp cũng không có tổng. (c) Có. Ngân sách là $\frac{10^k}{k!}$. Mỗi số bằng số đứng trước nhân với $\frac{10}k$. Từ $k=21$ trở đi, $\frac{10}k$ nhỏ hơn một nửa, nên phần còn lại có tổng.
3. Chẳng hạn ngày nào cũng lấy $h=2$: cân nặng là $\frac1n$, còn khe hở lớn nhất vẫn là $2$ xentimét. Lấy $h=\sqrt n$ cũng được. Khi đó cân nặng là $\frac1{2\sqrt n}$, dù lều mỗi ngày một cao.
4. Có. Từ ngày chung trở đi, độ cao của ốc lệch so với bản vẽ tại $x_n$ ít hơn khe hở cho phép. Bản vẽ không có bước nhảy (Truyện 14.3), nên độ cao của bản vẽ tại $x_n$ tiến về độ cao tại $c$. Trên ván của chuột chũi, ốc lúc nào cũng ngồi trên đỉnh ụ, ở độ cao $\frac12$, dù ốc đang tiến về chỗ $0$, nơi bản vẽ có độ cao $0$.
5. Các lớp là $\frac15;\frac15;\frac1{20};\frac1{20}$, và từ đó mỗi cặp bằng một phần tư cặp trước. Vậy độ cao là $\frac25\cdot\big(1+\frac14+\frac1{16}+\cdots\big)=\frac25\cdot\frac43=\frac8{15}$ mét.
6. Nhân ra thì gần như mọi thứ triệt tiêu, chỉ còn $1-x^{n+1}$, không quá $1$. Trong ngoặc có $n+1$ số hạng, không số nào nhỏ hơn $x^n$. Vậy $(1-x)\cdot(n+1)\cdot x^n\le1$. Do đó có ngày chung, tuy riêng $x^n$ thì không có.
7. Từ một ngày $N$ nào đó, mỗi mô hình ở mọi chỗ cách bản vẽ chưa đến $1$. Vậy mô hình của ngày $n$ và của ngày $N$ ở đâu cũng chênh nhau chưa đến $2$. Hiệu của chúng là một đa thức. Ra thật xa, lũy thừa cao nhất của một đa thức lấn át mọi lũy thừa khác, nên đa thức nào không phải hằng số cũng vượt qua mọi con số. Vậy hiệu ấy là hằng số. Vậy từ ngày $N$, mô hình nào cũng là mô hình của ngày $N$ cộng với một hằng số $c_n$. Tại chỗ $0$, các mô hình ổn định, nên các số $c_n$ có giới hạn $c$. Bản vẽ là mô hình của ngày $N$ cộng $c$, và đó là một đa thức.
:::

## Sổ tay của cả chương

| Câu hỏi | Trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Khi nào thì một dãy mô hình coi như hoàn thành? | Với mỗi khe hở cho phép: hội tụ điểm thì mỗi chỗ có ngày của mình, hội tụ đều thì một ngày cho mọi chỗ | Hãy hỏi: nêu chỗ trước, hay nêu ngày trước? |
| Làm sao biết có ngày chung? | Tìm khe hở lớn nhất của mỗi ngày, xem nó có tiến về 0 không | Vài chỗ trong bảng thì chưa cho thấy |
| Bản vẽ có bước nhảy không? | Không, nếu các mô hình không có bước nhảy và có ngày chung | Thiếu ngày chung thì chưa biết được gì |
| Có được cân mô hình thay cho bản vẽ không? | Được, khi có ngày chung và ván dài hữu hạn | Với độ dốc thì chính các độ dốc cần có ngày chung |
| Chưa biết bản vẽ mà biết trước ngày được không? | Được, nếu độ dày lớn nhất của các lớp có tổng | Không có tổng thì tiêu chuẩn im lặng |
| Đường cong không có bước nhảy thì phải trơn ở đâu đó? | Không nhất thiết. Ngọn đồi răng cưa không có độ dốc ở đâu | Vài cái góc chưa phải là trường hợp xấu nhất |
| Đa thức có đến sát được mọi đường cong như thế không? | Được, trên ván kể cả hai mép | Muốn đến một milimét có khi phải rất nhiều tay cầm |

::: {.verse}
**Ngày quét xưởng**

| Nạo hoài dốc hóa vách cao,
| Bác sơn hẹn một ngày nào cho ta.
| Ngày chung chung cả gần xa,
| Tháp kia một kí, cao qua mái nhà.
|
| Đồi răng mọc góc xòe ra,
| Thước đem kê khắp đâu mà chịu yên.
| Ai còn thắc mắc triền miên,
| Xin mời nêu trước, nêu liền, ngày chung.
:::

## Cánh cửa tiếp theo

Trời tối mà xưởng vẫn chưa quét xong. Bác Vessolm thắp ngọn đèn phía trên tấm ván dài, rồi thấy trong túi tạp dề còn một đơn đặt hàng nữa. Đơn rất ngắn. *Ngày 1: $1+x$. Ngày 2: $1+x+x^2$. Mỗi ngày thêm một lũy thừa, cái gì đã có thì để nguyên.*

"Cuối cùng cũng có người không đổi hết mọi thứ sau một đêm," bác nói. Với các tay cầm, cứ sang ngày mới là gần như mọi con số đứng trước các lũy thừa đều đổi. Đa thức này thì chỉ dài thêm ra. Nhưng đơn không ghi tấm ván phải dài bao nhiêu. Alice tính thử vài độ cao.

| Ngày | Tại $x=0{,}5$ | Tại $x=0{,}9$ | Tại $x=-1$ | Tại $x=2$ |
|---:|---:|---:|---:|---:|
| 1 | 1,5 | 1,9 | 0 | 3 |
| 2 | 1,75 | 2,71 | 1 | 7 |
| 5 | 1,969 | 4,69 | 0 | 63 |
| 10 | 1,999 | 6,86 | 1 | 2047 |

Tại 0,5, độ cao tiến về 2, tại 0,9 thì tiến về 10, chậm thôi. Tại $-1$, độ cao đổi qua đổi lại mãi, còn tại 2 thì vọt thủng mái nhà. Chương 4 đã biết tổng này: ở đâu có tổng thì tổng là $\frac1{1-x}$.

![Hình 3. Mô hình của ngày 2, 5, 10 và đường cong mà chúng tiến về. Ra ngoài hai đường đứt nét, mỗi đường đi một nẻo.](figs/04-vi.svg)

Oliver đặt ngón tay lên ván ở chỗ 0 rồi từ từ đưa sang phải. Ở đó độ cao ổn định, xa thêm một chút cũng vẫn ổn định. "Thế nếu có người gửi đến những con số khác, đặt trước các lũy thừa thì sao?" cậu hỏi. Ánh đèn làm thành một khoảng tròn trên ván, ngoài khoảng ấy không nhìn thấy gì. Một đa thức dài vô tận thì soi được bao xa?
