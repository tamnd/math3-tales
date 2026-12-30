---
title: Một bước tới, một bước lui ngắn hơn
form: 2
quote: "Sáng nay tôi đã mở và đóng mười một lần. Các vị quyết giùm cho."
by: "Cánh cổng ở cuối cây cầu đá phẳng"
---

Cánh cổng ở cuối cầu không quyết được là mình đang mở hay đang đóng. Oliver vừa đẩy một cái. Cổng chạy ra trên ngưỡng đá $1$ mét, lui về $\frac12$ mét, lại ra $\frac13$, về $\frac14$, và cứ thế, mỗi lần kẽo kẹt một tiếng.

Bà thợ nề Dolsemm quỳ bên cạnh, tay cầm búa và đục. Bác phải đục một cái khấc trên ngưỡng đá để cài chốt, đúng chỗ cánh cổng sẽ đứng yên. "Thế bao giờ mới yên?" bác hỏi. Alice nhìn cánh cổng, lúc ấy đang đi ra $\frac15$ mét. Một vật đi qua đi lại mà nhịp thứ $n$ dài $\frac1n$ mét thì làm gì có nhịp cuối.

![Hình 1. Đầu cánh cổng trên ngưỡng đá. Bắt đầu từ 0, ra tới 1 mét, lui về 1/2, ra tới 5/6 rồi lui về 7/12.](figs/01-vi.svg)

Liệu có thể biết cổng sẽ đứng yên ở đâu trong khi cổng còn đang đung đưa?

## Hai bức tường xích lại gần

"Phải chờ thôi," Oliver nói rồi ngồi xuống. Alice ghi lại những chỗ cánh cổng quay đầu.

| Nhịp | Ra hay vào (m) | Quay đầu ở (m), khoảng |
|---:|---:|---:|
| 1 | +1 | 1,000 |
| 2 | −1/2 | 0,500 |
| 3 | +1/3 | 0,833 |
| 4 | −1/4 | 0,583 |
| 5 | +1/5 | 0,783 |
| 6 | −1/6 | 0,617 |

Các số ở cột cuối là các tổng riêng, tức là tổng ghi lại sau từng nhịp. Số đầu là $1$, số thứ hai là $1-\frac12$, số thứ ba là $1-\frac12+\frac13$. Một tổng mà dấu cộng và dấu trừ thay phiên nhau gọi là **chuỗi đan dấu**:

$$1-\frac12+\frac13-\frac14+\frac15-\frac16+\cdots$$

Hãy chỉ đọc những chỗ quay đầu phía ngoài: $1{,}000$, $0{,}833$, $0{,}783$. Chúng lùi dần vào. Phải thế thôi, vì cổng đã lui về $\frac12$ mà chỉ ra lại có $\frac13$, làm sao tới được chỗ cũ. Bây giờ đọc những chỗ phía trong: $0{,}500$, $0{,}583$, $0{,}617$. Chúng nhích dần ra, cũng vì lý do ấy.

Vậy mỗi nhịp dựng lên một bức tường mà cổng không bao giờ vượt qua nữa. Sau hai nhịp đầu, cổng bị giữ giữa $0{,}5$ và $1$. Sau hai nhịp nữa, bị giữ giữa $0{,}583$ và $0{,}833$. Khoảng hở giữa hai chỗ quay đầu gần nhất dài bằng đúng nhịp vừa xong, và co lại về $0$.

![Hình 2. Các chỗ quay đầu của hai mươi nhịp. Phía ngoài hạ xuống, phía trong nhích lên, khoảng ở giữa khép lại.](figs/02-vi.svg)

Vì thế chỉ có một chỗ cho cổng đứng yên. Các chỗ phía trong tăng dần và có một cái trần, chẳng hạn điểm $1$. Như với hóa đơn của nhà hàng xóm, cái gì tăng mãi dưới một cái trần thì tiến về một số. Các chỗ phía ngoài giảm dần và có một cái sàn, nên chúng cũng tiến về một số. Hai số ấy cách nhau ít hơn bất kỳ nhịp nào, mà các nhịp thì tiến về $0$. Vậy hai số là một. Ta gọi số đó là $L$.

Đây là **tiêu chuẩn chuỗi đan dấu**. Tiêu chuẩn cần ba điều kiện: dấu thay phiên nhau, nhịp sau ngắn hơn nhịp trước, và các nhịp tiến về $0$. Khi ấy chuỗi có tổng.

## Đục ngay bây giờ

Bác Dolsemm đâu cần biết là có một chỗ như thế. Bác cần biết chỗ ấy nằm ở đâu, để còn về ăn tối. Nhưng bác đã thấy một điều mà hai bạn kia chưa thấy. Cổng luôn đứng yên ở giữa hai chỗ quay đầu gần nhất. Nếu cổng vừa quay đầu, và nhịp tới dài $\frac1{10}$ mét, thì chỗ $L$ nằm trên chính quãng đường của nhịp tới ấy. Vậy chỗ ấy cách đây không quá $\frac1{10}$ mét.

Thế là sai số không bao giờ lớn hơn nhịp đầu tiên mà bạn bỏ qua. Bạn còn biết cả phía: sau một nhịp ra thì cổng lố ra ngoài, sau một nhịp vào thì lố vào trong.

| Số nhịp đã xem | Cổng ở (m) | Sai số không quá (m) | Sai số thật, khoảng (m) |
|---:|---:|---:|---:|
| 9 | 0,745635 | 1/10 | 0,0525 |
| 99 | 0,698172 | 1/100 | 0,0050 |
| 999 | 0,693647 | 1/1000 | 0,0005 |
| 9999 | 0,693197 | 1/10000 | 0,00005 |

Cột cuối dùng đến số $L$ ghi ở phía dưới một chút. Mức chặn này đúng, có điều cánh cổng chậm quá: muốn thêm một chữ số thì phải xem số nhịp gấp mười. Và với cánh cổng này, sai số thật xấp xỉ một nửa mức chặn.

Bác Dolsemm cũng nhận ra điều ấy, cái đục vẫn cầm trong tay. Hai nhịp liền nhau dài gần bằng nhau. Vậy $L$ nằm gần đúng chính giữa hai chỗ quay đầu gần nhất, và bác vạch vào chính giữa. Sau mười nhịp, điểm giữa nằm ở $0{,}6956$ mét, chỉ sai có $2{,}5$ milimét. Sau một trăm nhịp thì chỉ sai một phần bốn mươi milimét, không cái đục nào khéo được đến thế.

![Hình 3. Các khoảng giữa hai chỗ quay đầu liền nhau. Khoảng sau nằm lọt trong khoảng trước, và chấm ở chính giữa đã gần đích từ sớm.](figs/03-vi.svg)

Số ấy là $L=0{,}693147\ldots$, tên gọi là logarit tự nhiên của $2$. Tên ấy nghĩa là gì, và vì sao cổng lại yên đúng ở đó, một chương sau trong sách sẽ cho thấy. Còn để đục cái khấc, biết đến milimét là vừa.

::: {.verse}
**Cánh cổng**

| Cổng ra rồi cổng lại vào,
| Vào thì ngắn lại, ra nào dài đâu.
| Khoảng này ôm trọn khoảng sau,
| Khoảng sau lại hẹp, dẫn nhau về gần.
| Cổng dù còn lắc nhiều lần,
| Hai nơi quay gót ta cần vạch đây.
| Chỗ yên nằm giữa quãng này,
| Cổng xoay sao nữa vẫn quay trở vào.
:::

## Hai cánh cổng không chịu yên

Oliver bắt đầu thử những cánh cổng khác trong đầu. Thiếu một trong ba điều kiện thì tiêu chuẩn không còn bảo đảm gì.

Ở cánh cổng thứ nhất, nhịp sau có ngắn hơn nhịp trước nhưng không tiến về $0$. Nhịp thứ $n$ dài $1+\frac1n$ mét. Các chỗ quay đầu là $2$, $0{,}5$, $1{,}833$, $0{,}583$. Phía ngoài lùi vào, phía trong nhích ra, nhưng giữa hai bên lúc nào cũng còn hơn một mét. Cánh cổng này sẽ đung đưa mãi giữa hai nơi.

Ở cánh cổng thứ hai, các nhịp tiến về $0$, nhưng không phải nhịp sau nào cũng ngắn hơn nhịp trước. Cổng đi ra $1,\frac12,\frac13,\ldots$ và đi vào $1,\frac14,\frac19,\ldots$. Nhịp thứ ba và thứ tư là ra $\frac12$, vào $\frac14$, rồi tiếp theo ra $\frac13$, vào $\frac19$. Các nhịp vào cộng lại chưa tới $2$. Còn các nhịp ra chính là những bậc nhô của chồng đá phẳng làm nên cây cầu, phiến trên nhô hơn phiến dưới, cộng lại thì vượt qua mọi con số. Vậy cánh cổng cứ lững thững bỏ đi dọc bờ sông.

Còn nếu dấu không thay phiên? Nếu các nhịp $1,\frac12,\frac13,\frac14,\ldots$ đều đi ra thì đó lại là các bậc nhô của chồng đá phẳng, và chúng vượt qua mọi chỗ trên sông.

![Hình 4. Phía trên, cánh cổng có các nhịp không tiến về 0. Phía dưới, cánh cổng ra nhiều hơn vào. Cả hai đều không đứng yên.](figs/04-vi.svg)

| Cánh cổng | Thay phiên? | Ngắn dần? | Về 0? | Có đứng yên? |
|---|---|---|---|---|
| $1,-\frac12,\frac13,-\frac14,\ldots$ | Có | Có | Có | Có |
| $2,-\frac32,\frac43,-\frac54,\ldots$ | Có | Có | Không | Không |
| $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$ | Có | Không | Có | Không |
| $1,\frac12,\frac13,\frac14,\ldots$ | Không | Có | Có | Không |

Hai điều kiện đầu dựng lên những bức tường, điều kiện thứ ba khép khoảng hở giữa chúng. Tiêu chuẩn chỉ nói rằng cánh cổng có đủ ba điều kiện thì sẽ đứng yên. Tiêu chuẩn không nói rằng mọi cánh cổng khác đều bỏ đi. Có những cánh cổng vẫn đứng yên dù vài nhịp hơi dài.

## Bốn nhịp cho một số sin

Trong một tam giác vuông, sin của một góc là cạnh đối diện góc ấy chia cho cạnh dài nhất. Máy tính bỏ túi có phím riêng để tính. Với góc một radian, khoảng $57$ độ, ta còn tính được bằng một tổng đan dấu:

$$\sin 1=1-\frac1{3!}+\frac1{5!}-\frac1{7!}+\frac1{9!}-\cdots$$

Ở đây $3!$ nghĩa là $1\cdot2\cdot3=6$, còn $5!=120$ và $7!=5040$. Vì sao sin lại là một tổng như thế thì để dành cho một chương sau, hôm nay bạn hãy tạm tin. Nhưng phải cộng đến đâu? Nhịp sau luôn ngắn hơn nhịp trước, và các nhịp tiến về $0$. Dừng sau bốn nhịp, bạn được $0{,}841468$. Nhịp tiếp theo sẽ là $\frac1{9!}$, tức là $\frac1{362\,880}$. Vậy sai số nhỏ hơn $0{,}000003$, và vì nhịp vừa xong là nhịp vào nên giá trị này hơi thiếu một chút.

![Hình 5. Bốn nhịp là đủ cho sin của 1. Nhịp thứ ba rất ngắn, nhịp thứ tư ngắn đến mức không còn thấy được. Thước bên trái không bắt đầu từ 0.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Hỏi gì một tổng có dấu cộng trừ thay phiên.](figs/06-vi.svg)

Alice khắc một bài thơ vào gỗ, ở chỗ chỉ khi cổng mở người ta mới thấy:

::: {.verse}
**Luật cái chốt**

| Khi thêm khi bớt thay phiên,
| Nhịp sau ngắn lại, nhịp liền ngắn thêm,
| Nhỏ dần về đến không, xem:
| Hai nơi quay gót, tổng kèm ở trong.
| Dừng tay thì lệch mấy, ông?
| Không hơn nhịp kế ta không tính vào.
:::

Cái chốt rơi vào khấc và nằm yên. Oliver đã ghi mỗi nhịp vào một mẩu giấy và xếp thành chồng theo đúng thứ tự. Đúng lúc ấy, con mèo Euclid nhảy lên chồng giấy, và giấy văng khắp ngưỡng cổng. Vẫn những mẩu giấy ấy, không thiếu mẩu nào. Nếu cánh cổng cũng đi đúng những nhịp ấy nhưng theo thứ tự khác, thì có đứng yên đúng vào cái khấc cũ không?

## Bí mật toán học

> **Tiêu chuẩn chuỗi đan dấu (Leibniz).** Cho $a_1\ge a_2\ge a_3\ge\cdots\ge0$ và $a_n\to0$. Khi đó
>
> $$\sum_{k=1}^\infty(-1)^{k+1}a_k=a_1-a_2+a_3-a_4+\cdots$$
>
> hội tụ. Tổng $L$ nằm giữa hai tổng riêng liền nhau $s_n$ và $s_{n+1}$ bất kỳ, nên $\lvert L-s_n\rvert\le a_{n+1}$.

Thừa số $(-1)^{k+1}$ bằng $+1$ khi $k$ lẻ, bằng $-1$ khi $k$ chẵn, nhờ thế mà dấu thay phiên nhau. Các số $a_k$ là độ dài của từng nhịp, không kể dấu. Tổng riêng $s_n$ là vị trí của cánh cổng sau $n$ nhịp. Chứng minh chính là bức tranh hai bức tường: $s_1\ge s_3\ge s_5\ge\cdots$ và $s_2\le s_4\le s_6\le\cdots$, còn khoảng cách $s_{2m-1}-s_{2m}=a_{2m}$ tiến về $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuỗi đan dấu | Cánh cổng đung đưa | Các tổng có dấu cộng trừ thay phiên |
| Hai bức tường | Phía ngoài lùi vào, phía trong nhích ra | Thấy rằng chỉ có một chỗ để đứng yên |
| Sai số | Nhịp đầu tiên bị bỏ qua | Biết lúc nào được dừng |
| Điểm giữa | Vạch của bác Dolsemm giữa hai chỗ quay đầu gần nhất | Đoán tốt hơn hẳn khi cổng chậm |
| Ba điều kiện | Cánh cổng bỏ đi dọc bờ sông | Kiểm tra trước khi dùng tiêu chuẩn |

## Thử nghĩ xem

1. Một cánh cổng đi các nhịp $+1,-\frac14,+\frac19,-\frac1{16},\ldots$. Có đứng yên không? Sau chín nhịp, sai số lớn nhất là bao nhiêu, và cổng đang lố ra ngoài hay lố vào trong?
2. Oliver muốn biết chỗ $L$ của cánh cổng đầu tiên với sai số không quá $\frac1{1\,000\,000}$. Theo mức chặn thì cậu cần xem bao nhiêu nhịp? Bạn khuyên cậu điều gì?
3. Có người nói: "Chuỗi có dấu cộng trừ thay phiên, số hạng tiến về $0$, thì có tổng." Bạn cho người ấy xem cánh cổng nào?

::: {.answers}
**Lời giải.** 1. Có, vì các nhịp $\frac1{n^2}$ ngắn dần và tiến về $0$. Sau chín nhịp, sai số không quá nhịp thứ mười, tức $\frac1{100}$ mét. Nhịp thứ chín là nhịp ra, nên cổng đang lố ra ngoài. 2. Theo mức chặn thì $999\,999$ nhịp là đủ, vì khi ấy nhịp thứ $1\,000\,000$ là nhịp đầu tiên bị bỏ qua. Tốt hơn là lấy điểm giữa hai chỗ quay đầu liền nhau rồi đi ăn tối. 3. Cánh cổng bỏ đi dọc bờ sông, $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$. Các nhịp tiến về $0$, nhưng không phải nhịp sau nào cũng ngắn hơn nhịp trước.
:::

## Ghi chú lịch sử

**Điểm giữa ở Kerala.** Madhava sống ở Kerala, miền tây nam Ấn Độ, khoảng từ năm 1350 đến năm 1425. Các tác phẩm toán của ông đã mất, nhưng những học giả Kerala đời sau, như Nilakantha, có thuật lại. Họ biết tổng đan dấu $1-\frac13+\frac15-\frac17+\cdots$, có giá trị $\frac\pi4$. Cánh cổng này cũng chậm. Theo lời họ, Madhava không chỉ dừng lại rồi thôi. Sau $n$ nhịp, ông thêm một số sửa sai với dấu thích hợp, và số đơn giản nhất là $\frac1{4n}$. Nhịp kế tiếp dài $\frac1{2n+1}$, vậy số sửa sai bằng khoảng một nửa nhịp ấy. Đó chính là cái vạch chính giữa của bác Dolsemm, nhưng đã có ở Kerala từ khoảng năm 1400.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Madhava of Sangamagrama", MacTutor, University of St Andrews.*
