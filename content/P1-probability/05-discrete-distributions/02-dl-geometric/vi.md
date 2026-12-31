---
title: Đợi vương miện
form: 2
quote: "Tôi không dám hắt hơi gần cái bình nữa. Đợi đến ngần này rồi, khéo chỉ một làn gió là nó rơi ra."
by: "Người đàn ông có chiếc đệm ngồi"
---

Trong nhà rút thăm có một chiếc ghế dài cho những ai muốn ở gần vương miện khi chuyện ấy xảy ra. Tám giờ kém mười lăm, Oliver ngồi xuống ghế, lược để sẵn trong túi, giày đánh bóng lộn. Bây giờ cậu đã có lá thăm của mình. Một anh thủy thủ ở phố Đèn Lồng đi biển một năm, cho cậu mượn chỗ của anh trong bình. Trong 500 lá thăm có một lá của Oliver, và cậu chỉ muốn biết mình sẽ phải ngồi đây bao lâu.

Đầu ghế bên kia là chỗ của một người đàn ông có chiếc đệm ngồi. Trên bức tường sau lưng ông có những vạch phấn bó thành từng bó gọn gàng, mỗi vạch là một buổi sáng ông đã đợi mà không được. Có cả thảy 900 vạch.

Oliver nhìn những vạch phấn, ban đầu là nể, sau đó là thèm. Lá thăm của cậu còn xanh lè, cậu nghĩ, chứ lá của ông này chắc đã chín nẫu, sắp tự rụng ra khỏi bình đến nơi. Cậu bèn ngỏ ý đổi. Lá đổi lá, Oliver bù thêm mấy ổ bánh mì ăn sáng. Người đàn ông vốn quyến luyến lá thăm của mình, nhưng ông cũng đang đói. Hai bên bắt tay, bà thư ký giữ bình ghi vụ đổi chác vào sổ. Bà nhìn Oliver qua gọng kính mà không nói gì.

Cậu có đổi được món hời không?

## Hai trăm bốn mươi ba người và những chén trà

Ta lấy lại chén trà có ba lá thăm, trong đó một lá là của mình. Mỗi sáng ta khuấy, rút, rồi thả lá thăm trở lại. Nhờ thế sáng nào cũng có cùng một xác suất $\frac13$, và ta giả thiết các buổi sáng độc lập với nhau, vì lần nào chén cũng được khuấy kỹ. Câu hỏi thì mới. Lần này ta không định trước số buổi sáng. Ta cứ rút cho đến khi trúng lá của mình, rồi ghi lại đó là buổi sáng thứ mấy. Con số ấy gọi là $T$.

Hãy tưởng tượng có 243 người, mỗi người một chén, và mọi việc diễn ra đúng theo các xác suất. Mỗi sáng, một phần ba số người đang ngồi được làm vua, đứng dậy ra về. Những người khác ngồi lại.

| Buổi sáng | Số người trên ghế trước khi rút | Được làm vua sáng nay | Còn phải đợi |
|---:|---:|---:|---:|
| 1 | 243 | 81 | 162 |
| 2 | 162 | 54 | 108 |
| 3 | 108 | 36 | 72 |
| 4 | 72 | 24 | 48 |
| 5 | 48 | 16 | 32 |

![Hình 1. Chiếc ghế dài trong năm buổi sáng. Phần màu cam đội vương miện ra về, phần màu xanh ở lại.](figs/01-vi.svg)

Muốn vương miện đến vào sáng thứ ba thì phải có hai lần thất bại rồi mới một lần thành công, và chỉ có đúng một dải như thế. Xác suất của dải ấy là $\frac23\cdot\frac23\cdot\frac13=\frac4{27}$, tức là 36 trong 243 người. Bây giờ lấy một xác suất $p$ bất kỳ và một buổi sáng bất kỳ, gọi số thứ tự của buổi ấy là $n$. Phải có $n-1$ lần thất bại, mỗi lần có xác suất $1-p$, rồi đến một lần thành công:

$$\mathbb{P}(T=n)=(1-p)^{n-1}\,p$$

Dòng sau luôn bằng dòng trước nhân với cùng một số $1-p$. Một dãy số có thói quen như vậy gọi là cấp số nhân, còn gọi là dãy hình học. Vì thế phân phối này có tên là **phân phối hình học**, ký hiệu $\operatorname{Geom}(p)$.

![Hình 2. Vương miện đầu tiên đến vào sáng 1, 2, 3 hay 4. Mỗi trường hợp chỉ có một dải, và xác suất của dải sau bằng hai phần ba dải trước.](figs/02-vi.svg)

Cột cuối của bảng còn đơn giản hơn. Ai còn ngồi đợi sau $n$ buổi sáng thì đã thất bại $n$ lần, nên $\mathbb{P}(T>n)=(1-p)^n$. Chỉ cần $n$ đủ lớn, số này nhỏ đến đâu cũng được. Xác suất phải đợi mãi mãi lại nhỏ hơn mọi số ấy, nên bằng 0. Dĩ nhiên ta phải tin rằng chiếc bình bền mãi với thời gian.

## Trung bình phải đợi bao lâu?

Ta có thể nhân số thứ tự của mỗi buổi sáng với số vua của buổi ấy rồi cộng mãi không dứt. Có một cách ngắn hơn. Cứ mỗi sáng ngồi xuống ghế, mỗi người nộp một chiếc bánh quy. Ai được làm vua vào sáng thứ năm thì đã nộp năm chiếc, đúng bằng thời gian người ấy đợi. Cuối cùng trong hộp có bao nhiêu bánh?

Đếm theo từng buổi sáng thì ra ngay cột thứ hai của bảng: $243+162+108+72+48+\cdots$ Gọi tổng này là $S$. Để riêng số đầu tiên ra thì mỗi số còn lại bằng hai phần ba số đứng ngay bên trái, nên cả phần còn lại bằng $\frac23S$. Số để riêng ra là chỗ chênh giữa hai tổng: $243=S-\frac23S=\frac13S$, suy ra $S=3\cdot243=729$. (Vì sao một tổng dài vô hạn như thế vẫn có giá trị thì Chương 4 của N1, quyển giải tích trong bộ truyện này, đã kể.) Chia cho 243 người, mỗi người 3 chiếc.

![Hình 3. Một phần chín chiếc ghế: 27 trong 243 người. Mỗi hàng là một người, mỗi thanh là một chiếc bánh. Đếm theo hàng thì được thời gian đợi. Đếm theo cột thì được số người trên ghế: 27 là một phần chín của 243, 18 của 162, 12 của 108 và 8 của 72. Những thanh trắng chưa rõ kết quả ra sao, hình không vẽ tiếp.](figs/03-vi.svg)

Như vậy trung bình phải đợi 3 buổi sáng, và nói chung là $\frac1p$. Nếu chỉ một lá thăm là của mình thì đó chính là số lá trong bình. Với Oliver, trung bình là 500 buổi sáng.

Nhưng 500 không phải là hạn chót để vương miện phải đến. Đây là 1000 người có lá thăm giống như của cậu, vẫn chia đúng theo các xác suất:

| Sau chừng này buổi sáng | Số người còn đợi, trong 1000 |
|---:|---:|
| 30 | 942 |
| 347 | 499 |
| 500 | 368 |
| 900 | 165 |
| 1500 | 50 |

![Hình 4. Số người còn đợi, trong 1000 người. Sau 347 buổi sáng đã có một nửa ra về, sớm hơn nhiều so với trung bình.](figs/04-vi.svg)

Sau 347 buổi sáng, một nửa đã đợi xong. Trung bình lớn hơn hẳn, vì có một số ít người phải đợi rất lâu, và những người ấy nộp rất nhiều bánh. Độ lệch chuẩn là $\frac{\sqrt{1-p}}p$, ở đây khoảng 499,5 buổi sáng, gần bằng trung bình. Công thức này ta tạm tin. Chứng minh nằm trong cẩm nang Math 3.0, cuốn sách có đủ các chứng minh đi kèm bộ truyện này. Đợi 900 buổi sáng không phải là chuyện cần tìm lý do. Cứ khoảng sáu người thì có một người như vậy.

## Lá thăm có bao giờ chín không?

Giờ hãy xét món hời của Oliver. Trở lại bảng những chén trà, và chỉ nhìn 108 người còn ngồi đó sau hai buổi sáng. Họ đã đợi hụt hai lần, và có người cảm thấy đã đến lượt mình. Trong ba buổi sáng tiếp theo, 36, 24 rồi 16 người trong số họ được làm vua.

| | Buổi đầu | Buổi thứ hai | Buổi thứ ba |
|---|---:|---:|---:|
| Cả 243 người, kể từ ngày đầu | $\frac{81}{243}=\frac13$ | $\frac{54}{243}=\frac29$ | $\frac{36}{243}=\frac4{27}$ |
| 108 người, sau hai lần hụt | $\frac{36}{108}=\frac13$ | $\frac{24}{108}=\frac29$ | $\frac{16}{108}=\frac4{27}$ |

Phần còn lại của bảng chính là cả bảng lặp lại một lần nữa, chỉ ít người hơn. Cắt bỏ khúc đầu. Những cột còn lại cộng vào chỉ được $\frac{108}{243}$, nên hãy chia mỗi cột cho $\frac{108}{243}$. Các cột cao lên, và ta gặp lại đúng bức tranh lúc ban đầu.

![Hình 5. Phân phối hình học. Cắt hai cột đầu, chia phần còn lại cho tỉ lệ người còn đợi, ta gặp lại đúng những cột cũ.](figs/05-vi.svg)

Như vậy, người đã đợi $m$ buổi sáng và người vừa mới đến có cùng một phân phối cho quãng đợi phía trước. Một quãng đợi như thế gọi là **không nhớ**. Viết bằng ký hiệu thì chỉ mất một dòng. Muốn đợi quá $m+n$ buổi sáng thì trước hết phải đợi quá $m$ buổi, nên trong những người còn ngồi đó sau $m$ buổi, tỉ lệ người đợi thêm quá $n$ buổi là

$$\frac{(1-p)^{m+n}}{(1-p)^m}=(1-p)^n$$

900 vạch phấn trên tường vẫn là chuyện có thật. Nhưng trước mặt người đàn ông có chiếc đệm, trung bình còn 500 buổi sáng nữa. Oliver cũng vậy, và chính ông vào ngày đầu tiên cũng vậy.

::: {.verse}
**Lá thăm chín**

| Quả hồng treo mãi trên cành,
| Nắng hong mấy bữa da xanh đỏ dần.
| Lá thăm khuấy đủ nghìn lần,
| Rút ra, thả lại, vẫn ngần ấy thôi.
| Bình không ghi sổ ai ngồi,
| Phần năm trăm ấy muôn đời chẳng tăng.
:::

## Chiếc chén biết nhớ

Thế cảm giác "sắp đến lượt" từ đâu mà ra? Cảm giác ấy đúng, nhưng đúng với một chiếc chén khác. Giả sử lá nào rút ra rồi thì nằm lại trên bàn. Khi ấy hai lá của người lạ lần lượt rời khỏi chén, và lần rút thứ ba chắc chắn là lá của ta.

| Xác suất trúng, nếu từ đầu chưa trúng | Thăm được thả lại | Thăm nằm lại trên bàn |
|---|---:|---:|
| ở lần rút thứ nhất | $\frac13$ | $\frac13$ |
| ở lần rút thứ hai | $\frac13$ | $\frac12$ |
| ở lần rút thứ ba | $\frac13$ | $1$ |

![Hình 6. Hai chiếc chén sau khi đã rút phải hai lá của người lạ. Bên trái, hai lá ấy đã trở lại chén. Bên phải, chúng nằm trên bàn.](figs/06-vi.svg)

Trong chiếc chén thứ hai, lá thăm quả thật có chín dần. Sợi dây giày cũng giống chiếc chén này: dùng ba năm thì mòn hơn dây mới, và chẳng còn bền được lâu. Một vật nhớ được khi có cái gì đó bên trong nó thay đổi. Còn chiếc bình lớn thì sáng nào cũng được trả về đúng tình trạng cũ, nên trong đó chẳng có chỗ nào để ghi 900 vạch phấn.

Chiều ngược lại cũng đúng. Giả sử một quãng đợi đếm bằng buổi sáng và không nhớ gì. Khi đó sáng nào xác suất phải đợi tiếp cũng như nhau. Gọi xác suất ấy là $1-p$ thì sau $n$ buổi sáng, tỉ lệ người còn đợi là $(1-p)^n$, đúng như ở phân phối hình học. Vì vậy trong các phân phối trên $1,2,3,\dots$, chỉ phân phối hình học là không nhớ.

## Còn lần thứ hai?

Oliver lại nghĩ xa hơn. Làm vua một lần thì có thể là ăn may. Bao lâu thì được lần thứ hai? Với chén trà, giả sử lần thứ hai rơi vào sáng thứ tư. Khi đó ô cuối phải có vương miện, và trong ba ô trước nó có đúng một ô nữa. Có ba dải như vậy, mỗi dải có xác suất $(\frac13)^2(\frac23)^2$, cộng lại là $\frac4{27}$. Nói chung, ô cuối đã định sẵn, còn $r-1$ lần thành công kia tự chọn chỗ trong $n-1$ ô đầu. Đó là **phân phối nhị thức âm**. Phân phối này trả lời câu hỏi: lần thành công thứ $r$ đến vào lúc nào?

![Hình 7. Vương miện thứ hai đến vào sáng thứ tư. Ô cuối chắc chắn có vương miện, còn chiếc đầu tiên có ba chỗ để chọn.](figs/07-vi.svg)

Tìm trung bình thì không cần một tổng mới. Trao xong vương miện thứ nhất, chiếc bình chẳng hề biết vừa có chuyện gì, và quãng đợi bắt đầu lại với đúng phân phối cũ. Hai quãng đợi, mỗi quãng trung bình 3 buổi, cộng lại là 6. Với $r$ lần thành công thì trung bình là $\frac rp$.

Tám giờ chín phút, bà thư ký xắn tay áo, khuấy bình, rồi đọc tên một bà mới làm vua hôm kia. Người đàn ông có chiếc đệm đã ăn hết mấy ổ bánh mì. Ông nhớ lá thăm cũ, và khẽ hỏi có đổi lại được không. Oliver bằng lòng ngay. Bà thư ký ghi vào sổ lần thứ hai. Sau cả hai lần đổi, xác suất của mỗi người vẫn y nguyên.

## Con đường đã đi

![Hình 8. Các bước của truyện này, từ dải giấy đầu tiên đến vương miện thứ hai.](figs/08-vi.svg)

::: {.verse}
**Chiếc ghế dài**

| Trung bình năm trăm buổi,
| Quá nửa chẳng chờ lâu.
| Những ai ngồi nghìn sáng
| Bù cho người về mau.
|
| Dù ngồi nghìn ngày trọn
| Hay vừa đến ban mai,
| Trung bình từng ấy nữa:
| Chiếc bình chẳng nhớ ai.
:::

Trên bàn vẫn còn một chiếc chén, chiếc mà lá thăm không được trả lại. Một tuần nữa có đám rước, và thị trấn cần bảy người rước vương miện. Bảy lá thăm sẽ được bốc cùng một lúc, gọn trong một nắm tay. Khi lá này làm đổi khác chiếc bình đối với lá kia, các xác suất sẽ ra sao?

## Bí mật toán học

> **Phân phối hình học.** Xét các phép thử độc lập có cùng xác suất thành công $p$, với $0<p\le1$. Gọi $T$ là số thứ tự của phép thử thành công đầu tiên. Khi đó $T$ có phân phối $\operatorname{Geom}(p)$. Với $n=1,2,3,\dots$
>
> $$\mathbb{P}(T=n)=(1-p)^{n-1}p,\qquad \mathbb{P}(T>n)=(1-p)^n$$
>
> **Kỳ vọng và phương sai.** $\mathbb{E}[T]=\dfrac1p$ và $\operatorname{Var}(T)=\dfrac{1-p}{p^2}$.
>
> **Không nhớ.** Nếu $0<p<1$ thì với mọi số nguyên $m,n\ge0$
>
> $$\mathbb{P}(T>m+n\mid T>m)=\mathbb{P}(T>n)$$
>
> Trong các phân phối trên $1,2,3,\dots$, chỉ phân phối hình học có tính chất này với mọi $m$ và $n$ sao cho $\mathbb{P}(T>m)>0$.
>
> **Lần thành công thứ $r$.** Gọi $N$ là số thứ tự của phép thử có lần thành công thứ $r$. Khi đó $N$ có phân phối $\operatorname{NegBin}(r,p)$. Với $n=r,r+1,\dots$
>
> $$\mathbb{P}(N=n)=\binom{n-1}{r-1}p^r(1-p)^{n-r}$$
>
> Kỳ vọng của $N$ là $r/p$.

Cách đọc các ký hiệu: vạch đứng trong $\mathbb{P}(A\mid B)$ đọc là "biết rằng", và cả ký hiệu là xác suất của $A$ khi chỉ xét những trường hợp mà $B$ đã xảy ra. $\operatorname{Geom}(p)$ cũng chính là $\operatorname{NegBin}(1,p)$. Phương sai ở đây ta tạm tin, chứng minh trong cẩm nang dùng chuỗi lũy thừa. Có sách chỉ đếm số lần thất bại trước lần thành công đầu tiên. Số đó là $T-1$, có trung bình $\frac1p-1$, vì vậy hãy xem trước cuốn sách đang nói về số nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối hình học | Chiếc ghế dài, mỗi sáng cùng một tỉ lệ người ra về | Hỏi lần thành công đầu tiên đến khi nào |
| Trung bình $1/p$ | Mỗi buổi sáng ngồi ghế nộp một chiếc bánh quy | Biết tính đều ra phải đợi bao lâu |
| Một nửa đã xong | 347 buổi sáng, còn trung bình là 500 | Để không coi trung bình là lời hứa |
| Không nhớ | Cắt đi, kéo cao, lại ra bức tranh cũ | Thấy rằng không có gì là "đến lượt" |
| Phân phối nhị thức âm | Ô cuối chắc chắn có vương miện | Hỏi lần thành công thứ $r$ đến khi nào |

## Thử nghĩ xem

1. Trong một trò chơi, phải gieo được mặt sáu mới được xuất phát. Bạn đã gieo sáu lần mà chưa được. Xác suất để sáu lần gieo tiếp theo cũng không có mặt sáu là bao nhiêu?
2. Mỗi sáng, phố Đèn Lồng có vua với xác suất $\frac1{50}$. Trung bình phố phải đợi bao nhiêu buổi sáng mới có vương miện đầu tiên? Sau bao nhiêu buổi sáng thì xác suất đã có vương miện lớn hơn một nửa?
3. Có người nói: "Đến lúc được làm vua, người đàn ông có chiếc đệm sẽ đợi trung bình 1400 buổi sáng, vậy với ông ấy trung bình đâu phải là 500." Nói thế có đúng không?

::: {.answers}
**Lời giải.** 1. $(\frac56)^6\approx0{,}33$, bằng đúng xác suất lúc mới bắt đầu chơi. 2. Trung bình 50 buổi sáng. Muốn quá một nửa thì cần $0{,}98^n<\frac12$. Với $n=34$ vế trái khoảng $0{,}503$, với $n=35$ khoảng $0{,}493$, vậy là sau 35 buổi sáng. 3. Cả hai con số đều đúng, nhưng trả lời hai câu hỏi khác nhau. 500 là trung bình của cả quãng đợi cho tất cả mọi người, tính từ ngày đầu. 1400 là trung bình của riêng những người đã đợi 900 buổi sáng: 900 buổi ấy cộng thêm 500 buổi nữa.
:::

## Ghi chú lịch sử

**Fermat và lần gieo thứ tư.** Năm 1654, Pierre de Fermat viết thư cho Blaise Pascal về một người chơi được gieo xúc xắc tám lần để tìm một mặt đã chọn. Nếu người ấy nhường đi một lần gieo khi cuộc chơi chưa bắt đầu thì lần gieo đó đáng giá bao nhiêu? Lần thứ nhất đáng $\frac16$ số tiền, lần thứ hai $\frac5{36}$, lần thứ ba $\frac{25}{216}$, lần thứ tư $\frac{125}{1296}$. Đó chính là các dòng của phân phối hình học. Rồi Fermat đính chính với bạn mình. Nếu đã gieo thật ba lần và đều hụt, thì lần thứ tư không phải đáng $\frac{125}{1296}$ mà lại là $\frac16$ của toàn bộ số tiền. Ông viết rằng theo lẽ thường, lần gieo nào cũng phải đáng giá như nhau.

*Nguồn: "Fermat and Pascal on Probability", thư từ năm 1654, bản tiếng Anh, Đại học York, Materials for the History of Statistics.*

**Phân phối cũ, tên mới.** Tên gọi "phân phối hình học" có trong cuốn sách giáo khoa của William Feller in năm 1950. Ý tưởng thì có từ lâu hơn nhiều. Nhà sử học Anders Hald cho rằng một lập luận của Fermat năm 1654 đã dựa trên chính phân phối này. Nếu ông nói đúng thì ý tưởng này ra đời trước cuốn sách kia khoảng ba trăm năm.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*
