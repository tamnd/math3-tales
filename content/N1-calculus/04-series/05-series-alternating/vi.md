---
title: Một bước tới, một bước lui ngắn hơn
form: 2
quote: "Sáng nay tôi đã mở và đóng mười một lần. Các vị quyết giùm cho."
by: "Cánh cổng ở cuối cây cầu đá phẳng"
---

Cánh cổng ở cuối cầu không quyết được là mình đang mở hay đang đóng. Oliver vừa đẩy một cái. Cổng đưa ra trên ngưỡng đá $1$ mét, lui về $\frac12$ mét, lại ra $\frac13$, về $\frac14$, và cứ thế, mỗi lần kẽo kẹt một tiếng.

Bác thợ nề Dolsemm quỳ bên cạnh, tay cầm búa và đục. Bác phải đục một cái khấc trên ngưỡng đá để cài chốt, đúng chỗ cánh cổng sẽ đứng yên. "Thế bao giờ mới yên?" bác hỏi. Alice nhìn cánh cổng, lúc ấy đang đi ra $\frac15$ mét. Một vật đi qua đi lại mà lần thứ $n$ đi $\frac1n$ mét thì làm gì có lần cuối.

![Hình 1. Đầu cánh cổng trên ngưỡng đá. Bắt đầu từ 0, ra tới 1 mét, lui về 1/2, ra tới 5/6 rồi lui về 7/12.](figs/01-vi.svg)

Liệu có thể biết cổng sẽ đứng yên ở đâu trong khi cổng còn đang đưa?

## Hai bức tường xích lại gần

"Phải chờ thôi," Oliver nói rồi ngồi xuống. Alice ghi lại những chỗ cánh cổng quay đầu.

| Lần đưa | Ra hay vào (m) | Quay đầu ở (m), khoảng |
|---:|---:|---:|
| 1 | +1 | 1,000 |
| 2 | −1/2 | 0,500 |
| 3 | +1/3 | 0,833 |
| 4 | −1/4 | 0,583 |
| 5 | +1/5 | 0,783 |
| 6 | −1/6 | 0,617 |

Các số ở cột cuối là các tổng riêng, tức là tổng ghi lại sau từng lần. Số đầu là $1$, số thứ hai là $1-\frac12$, số thứ ba là $1-\frac12+\frac13$. Một tổng mà dấu cộng và dấu trừ thay phiên nhau gọi là **chuỗi đan dấu**:

$$1-\frac12+\frac13-\frac14+\frac15-\frac16+\cdots$$

Hãy chỉ đọc những chỗ quay đầu phía ngoài: $1{,}000$, $0{,}833$, $0{,}783$. Chúng lùi dần vào. Phải thế thôi, vì cổng đã lui về $\frac12$ mà chỉ ra lại có $\frac13$, làm sao tới được chỗ cũ. Bây giờ đọc những chỗ phía trong: $0{,}500$, $0{,}583$, $0{,}617$. Chúng nhích dần ra, cũng vì lý do ấy.

Vậy mỗi lần đưa dựng lên một bức tường mà cổng không bao giờ vượt qua nữa. Sau hai lần đầu, cổng bị giữ giữa $0{,}5$ và $1$. Sau hai lần nữa, bị giữ giữa $0{,}583$ và $0{,}833$. Khoảng hở giữa hai chỗ quay đầu cuối cùng dài bằng đúng lần đưa cuối, và co lại về $0$.

![Hình 2. Các chỗ quay đầu của hai mươi lần đưa. Phía ngoài hạ xuống, phía trong nhích lên, khoảng ở giữa khép lại.](figs/02-vi.svg)

Vì thế chỉ có một chỗ cho cổng đứng yên. Các chỗ phía trong tăng dần và có một cái trần, chẳng hạn điểm $1$, nên chúng tiến về một số. Các chỗ phía ngoài giảm dần và có một cái sàn, nên chúng cũng tiến về một số. Hai số ấy cách nhau ít hơn bất kỳ lần đưa nào, mà các lần đưa thì tiến về $0$. Vậy hai số là một. Ta gọi số đó là $L$.

Đây là **tiêu chuẩn chuỗi đan dấu**: nếu các lần đưa đổi dấu luân phiên, lần sau ngắn hơn lần trước, và tiến về $0$, thì chuỗi có tổng.

## Đục ngay bây giờ

Bác Dolsemm đâu cần biết là có một chỗ như thế. Bác cần biết chỗ ấy nằm ở đâu, để còn về ăn tối. Nhưng bác đã thấy một điều mà hai bạn kia chưa thấy. Cổng luôn đứng yên ở giữa hai chỗ quay đầu cuối cùng. Nếu cổng vừa quay đầu, và lần đưa tới dài $\frac1{10}$ mét, thì chỗ $L$ nằm trên chính quãng đường của lần đưa tới ấy. Vậy chỗ ấy cách đây không quá $\frac1{10}$ mét.

Thế là sai số không bao giờ lớn hơn lần đưa đầu tiên mà bạn bỏ qua. Bạn còn biết cả phía: sau một lần đưa ra thì cổng ở quá phía ngoài, sau một lần lui về thì ở quá phía trong.

| Số lần đã xem | Cổng ở (m) | Sai số không quá (m) | Thật ra khoảng (m) |
|---:|---:|---:|---:|
| 9 | 0,745635 | 1/10 | 0,0525 |
| 99 | 0,698172 | 1/100 | 0,0050 |
| 999 | 0,693647 | 1/1000 | 0,0005 |
| 9999 | 0,693197 | 1/10000 | 0,00005 |

Mức chặn này đáng tin, có điều cánh cổng chậm quá. Muốn thêm một chữ số thì phải xem số lần gấp mười. Và hãy nhìn cột cuối: sai số thật lần nào cũng xấp xỉ một nửa mức chặn.

Bác Dolsemm cũng nhận ra điều ấy, cái đục vẫn cầm trong tay. Hai lần đưa liền nhau dài gần bằng nhau. Vậy $L$ nằm gần ngay chính giữa hai chỗ quay đầu cuối cùng, và bác vạch vào chính giữa. Sau mười lần đưa, điểm giữa nằm ở $0{,}6956$ mét, chỉ sai có $2{,}5$ mi-li-mét. Sau một trăm lần thì chỉ sai một phần bốn mươi mi-li-mét, không cái đục nào khéo được đến thế.

![Hình 3. Các khoảng giữa hai chỗ quay đầu liền nhau. Khoảng sau nằm lọt trong khoảng trước, và chấm ở chính giữa đã gần đích từ sớm.](figs/03-vi.svg)

Chính số ấy là $L=0{,}693147\ldots$, logarit tự nhiên của $2$. Vì sao lại đúng là số này thì một chương sau trong sách sẽ cho thấy. Còn để đục cái khấc, biết đến mi-li-mét là vừa.

::: {.verse}
**Cánh cổng**

| Cổng ra rồi cổng lại vào,
| Vào thì ngắn lại, ra nào dài đâu.
| Khoảng này ôm trọn khoảng sau,
| Khoảng sau lại hẹp, dẫn nhau về gần.
| Đừng chờ cổng đứng yên dần,
| Hai đầu mút cuối, cứ cầm thước ra.
| Cổng dù kẽo kẹt rên la,
| Chốt kia nằm giữa, chẳng xa chỗ nào.
:::

## Hai cánh cổng không chịu yên

Oliver bắt đầu thử những cánh cổng khác trong đầu. Quy tắc đòi ba điều, và thiếu điều nào cũng không xong.

Ở cánh cổng thứ nhất, lần sau có ngắn hơn lần trước nhưng không tiến về $0$. Lần thứ $n$ dài $1+\frac1n$ mét. Các chỗ quay đầu là $2$, $0{,}5$, $1{,}833$, $0{,}583$. Phía ngoài lùi vào, phía trong nhích ra, nhưng giữa hai bên lúc nào cũng còn hơn một mét. Cánh cổng này sẽ đưa qua đưa lại mãi giữa hai nơi.

Ở cánh cổng thứ hai, các lần đưa tiến về $0$, nhưng không phải lần sau nào cũng ngắn hơn lần trước. Cổng đi ra $1,\frac12,\frac13,\ldots$ và đi vào $1,\frac14,\frac19,\ldots$. Lần thứ ba và thứ tư là ra $\frac12$, vào $\frac14$, rồi tiếp theo ra $\frac13$, vào $\frac19$. Các lần đi vào cộng lại chưa tới $2$. Còn các lần đi ra chính là những bậc nhô của chồng đá phẳng làm nên cây cầu, phiến trên nhô hơn phiến dưới, cộng lại thì vượt qua mọi con số. Vậy cánh cổng cứ lững thững bỏ đi dọc bờ sông.

![Hình 4. Phía trên, cánh cổng có các lần đưa không tiến về 0. Phía dưới, cánh cổng ra nhiều hơn vào. Cả hai đều không đứng yên.](figs/04-vi.svg)

| Cánh cổng | Lần sau luôn ngắn hơn? | Tiến về 0? | Có đứng yên? |
|---|---|---|---|
| $1,-\frac12,\frac13,-\frac14,\ldots$ | Có | Có | Có |
| $2,-\frac32,\frac43,-\frac54,\ldots$ | Có | Không | Không |
| $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$ | Không | Có | Không |

Điều kiện "lần sau ngắn hơn lần trước" dựng lên những bức tường. Điều kiện "tiến về $0$" khép khoảng hở giữa chúng. Quy tắc chỉ nói rằng cánh cổng có đủ các điều ấy thì sẽ đứng yên. Quy tắc không nói cánh cổng nào khác cũng bỏ đi: có những cánh cổng vẫn đứng yên dù vài lần đưa hơi dài.

## Máy tính biết sin bằng cách nào?

Bạn bấm phím sin của $1$. (Số $1$ ở đây là góc một radian, khoảng $57$ độ.) Nhiều chương trình tính số này bằng một tổng đan dấu:

$$\sin 1=1-\frac1{3!}+\frac1{5!}-\frac1{7!}+\frac1{9!}-\cdots$$

Ở đây $3!$ nghĩa là $1\cdot2\cdot3=6$, còn $5!=120$ và $7!=5040$. Vì sao sin lại là một tổng như thế thì để dành cho một chương sau, hôm nay bạn hãy tạm tin. Nhưng phải cộng đến đâu? Lần sau luôn ngắn hơn lần trước, và tiến về $0$. Dừng sau bốn lần, bạn được $0{,}841468$. Lần tiếp theo sẽ là $\frac1{9!}$, tức là $\frac1{362880}$. Vậy sai số nhỏ hơn $0{,}000003$, và vì lần cuối là lần lui về nên giá trị này hơi thiếu một chút. Bạn không cần bảng tra nào để kiểm lại. Lần đưa đầu tiên bị bỏ qua đã nói hết.

![Hình 5. Bốn lần đưa là đủ cho sin của 1. Từ lần thứ ba trở đi, các lần đưa quá ngắn, ở tỉ lệ này không còn thấy được.](figs/05-vi.svg)

Còn một điều nữa Alice ghi ở lề giấy. Các lần đưa $1,\frac12,\frac13,\frac14,\ldots$ chính là các bậc nhô của chồng đá phẳng. Nếu lần nào cũng đi ra thì chúng vượt qua mọi chỗ trên sông. Chỉ vì một nửa số lần quay trở vào mà cánh cổng mới đứng yên.

## Con đường đã đi

![Hình 6. Hỏi gì một tổng có dấu cộng trừ thay phiên.](figs/06-vi.svg)

Cô khắc bài thơ thứ hai vào gỗ, ở chỗ chỉ khi cổng mở người ta mới thấy:

::: {.verse}
**Luật cái chốt**

| Khi thêm khi bớt thay phiên,
| Bước sau kém bước nằm liền trước đây,
| Rồi về tới số không này:
| Hai đầu mút cuối kẹp ngay tổng vào.
| Dừng tay thì lệch chừng nào?
| Không hơn bước kế, hỏi sao cũng vừa.
:::

Cái chốt rơi vào khấc và nằm yên. Oliver đã ghi mỗi lần đưa vào một mẩu giấy, cộng và trừ xếp xen kẽ. Đúng lúc ấy, con mèo Euclid nhảy lên chồng giấy, và giấy văng khắp ngưỡng cổng. Vẫn những mẩu giấy ấy, không thiếu mẩu nào. Nếu cánh cổng cũng đưa đúng những lần ấy nhưng theo thứ tự khác, thì có đứng yên đúng vào cái khấc cũ không?

## Bí mật toán học

> **Tiêu chuẩn chuỗi đan dấu (Leibniz).** Cho $a_1\ge a_2\ge a_3\ge\cdots\ge0$ và $a_n\to0$. Khi đó
>
> $$\sum_{k=1}^\infty(-1)^{k+1}a_k=a_1-a_2+a_3-a_4+\cdots$$
>
> hội tụ. Tổng $L$ nằm giữa hai tổng riêng liền nhau $s_n$ và $s_{n+1}$ bất kỳ, nên $\lvert L-s_n\rvert\le a_{n+1}$.

Thừa số $(-1)^{k+1}$ bằng $+1$ khi $k$ lẻ, bằng $-1$ khi $k$ chẵn, nhờ thế mà dấu thay phiên nhau. Các số $a_k$ là độ dài của từng lần đưa, không kể dấu. Tổng riêng $s_n$ là chỗ của cánh cổng sau $n$ lần. Chứng minh chính là bức tranh hai bức tường: $s_1\ge s_3\ge s_5\ge\cdots$ và $s_2\le s_4\le s_6\le\cdots$, còn khoảng cách $s_{2m-1}-s_{2m}=a_{2m}$ tiến về $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuỗi đan dấu | Cánh cổng đưa ra đưa vào | Các tổng có dấu cộng trừ thay phiên |
| Hai bức tường | Phía ngoài lùi vào, phía trong nhích ra | Thấy rằng chỉ có một chỗ để đứng yên |
| Sai số | Lần đưa đầu tiên bị bỏ qua | Biết lúc nào được dừng |
| Điểm giữa | Vạch của bác Dolsemm giữa hai chỗ quay đầu cuối | Đoán tốt hơn hẳn khi cổng chậm |
| Cả hai điều kiện | Cánh cổng bỏ đi dọc bờ sông | Kiểm tra trước khi dùng quy tắc |

## Thử nghĩ xem

1. Một cánh cổng đưa $+1,-\frac14,+\frac19,-\frac1{16},\ldots$. Có đứng yên không? Sau chín lần, sai số lớn nhất là bao nhiêu, và cổng đang ở quá phía ngoài hay quá phía trong?
2. Oliver muốn biết chỗ $L$ của cánh cổng đầu tiên với sai số không quá $\frac1{1000000}$. Theo mức chặn thì cậu cần xem bao nhiêu lần đưa? Bạn khuyên cậu điều gì?
3. Có người nói: "Chuỗi có dấu cộng trừ thay phiên, số hạng tiến về $0$, thì có tổng." Bạn cho người ấy xem cánh cổng nào?

::: {.answers}
**Lời giải.** 1. Có, vì các lần đưa $\frac1{n^2}$ ngắn dần và tiến về $0$. Sau chín lần, sai số không quá lần thứ mười, tức $\frac1{100}$ mét. Lần thứ chín là lần đưa ra, nên cổng đang ở quá phía ngoài. 2. Theo mức chặn thì $999999$ lần là đủ, vì khi ấy lần thứ $1000000$ là lần đầu tiên bị bỏ qua. Tốt hơn là lấy điểm giữa hai chỗ quay đầu liền nhau rồi đi ăn tối. 3. Cánh cổng bỏ đi dọc bờ sông, $1,-1,\frac12,-\frac14,\frac13,-\frac19,\ldots$. Các lần đưa tiến về $0$, nhưng không phải lần sau nào cũng ngắn hơn lần trước.
:::

## Ghi chú lịch sử

**Điểm giữa ở Kerala.** Madhava sống ở Kerala, miền tây nam Ấn Độ, khoảng từ năm 1350 đến năm 1425. Các tác phẩm toán của ông đã mất, nhưng những học giả Kerala đời sau, như Nilakantha, có thuật lại. Họ biết tổng đan dấu $1-\frac13+\frac15-\frac17+\cdots$, có giá trị $\frac\pi4$. Cánh cổng này cũng chậm. Nhưng Madhava không chỉ dừng lại rồi thôi. Sau $n$ lần đưa, ông thêm một số sửa sai với dấu thích hợp, và số đơn giản nhất là $\frac1{4n}$. Lần đưa kế tiếp dài $\frac1{2n+1}$, vậy số sửa sai bằng khoảng một nửa lần ấy. Đó chính là vạch ở điểm giữa của bác Dolsemm, vạch ở Kerala vào khoảng năm 1400.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Madhava of Sangamagrama", MacTutor, University of St Andrews.*
