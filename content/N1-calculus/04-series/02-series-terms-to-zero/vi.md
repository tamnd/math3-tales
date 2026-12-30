---
title: Những bước nhỏ đi rất xa
form: 2
quote: "Tôi đặt một cây cầu. Tôi có đặt quả núi nào đâu."
by: "Ông trưởng làng, sau khi đọc hóa đơn của bác Dolsemm"
---

Bác Dolsemm bán đá theo phiến, và chưa bao giờ hỏi khách cần bao nhiêu phiến. Bác là một nữ thợ nề, người to khỏe, điềm đạm, lông mày lúc nào cũng dính bụi trắng. Đá của bác dài $2$ mét, dày $5$ xentimét. Không vữa, cũng không đinh. Bác đặt phiến nọ lên phiến kia, để phiến trên nhô ra mặt sông, rồi đi ăn trưa. Phiến đá vẫn nằm yên đó.

Cô bé Alice và cậu Oliver đứng xem trên bờ, chỗ cây cầu xây dở. Phiến trên cùng nhô ra $1$ mét so với phiến thứ hai. Phiến thứ hai nhô ra $\frac12$ mét so với phiến thứ ba, phiến thứ ba $\frac13$, phiến thứ tư $\frac14$. Phiến mới bao giờ cũng được lót xuống dưới cùng. Còn nhấc cả chồng đá lên bằng cách nào thì bác Dolsemm bảo: tiền công ấy đã tính trong giá.

![Hình 1. Năm phiến đá trên bờ. Từ trên xuống, các bậc nhô là 1, 1/2, 1/3, 1/4 và 1/5 mét.](figs/01-vi.svg)

Bậc sau nào cũng ngắn hơn bậc trước. Vậy một chồng đá như thế vươn ra sông được bao xa?

## Oliver cược món tráng miệng

"Chưa tới ba mét là hết cỡ," Oliver nói. Cậu có lý do hẳn hoi. Cậu quen một khách bộ hành mỗi ngày đi một nửa quãng còn lại, và các chặng $\frac12+\frac14+\frac18+\cdots$ cộng lại không bao giờ quá $1$. Mấy bậc đá này cũng ngắn dần, vậy thế nào chẳng có lúc phải dừng.

Cậu đem món tráng miệng ra cược. Alice ngồi cộng các bậc.

| Số phiến đá | Nhô ra (m) |
|---:|---:|
| 1 | 1,000 |
| 2 | 1,500 |
| 3 | 1,833 |
| 4 | 2,083 |
| 11 | 3,020 |
| 31 | 4,027 |
| 83 | 5,002 |

Với $4$ phiến, chồng đá đã nhô ra hơn $2$ mét. Tức là cả phiến trên cùng đã ra khỏi bờ, và chỉ còn mấy phiến đá kia đỡ lấy. Với $11$ phiến, Oliver mất món tráng miệng. Cậu cược luôn món của ngày mai cho mốc bốn mét, rồi món của ngày kia cho mốc năm mét.

![Hình 2. Chồng đá nhô ra bao xa, tính đến 90 phiến. Thêm được một mét thì tốn nhiều đá hơn hẳn mét trước.](figs/02-vi.svg)

Nhưng thua ba món tráng miệng chưa phải là một chứng minh. Đường cong cứ thoải dần, biết đâu chưa tới sáu mét đã đứng lại. Bảng số chỉ cho ta sinh nghi. Ta cần một lý do.

## Vì sao đá không rơi?

Trước hết, sao chồng đá lại không đổ? Một vật nằm yên trên mép nếu trọng tâm không vượt ra ngoài mép. Trọng tâm của một phiến đá nằm chính giữa, cách đầu phiến $1$ mét. Nên một phiến được nhô ra $1$ mét, và lúc ấy vừa đủ để không đổ. (Khi làm thật, bác Dolsemm kéo lùi vào bằng bề ngang một ngón tay.)

Mấy vật nặng bằng nhau thì trọng tâm chung nằm ở trung bình các vị trí. Hai đứa trẻ nặng bằng nhau ngồi bập bênh thì điểm tựa ở chính giữa hai đứa. Bây giờ lấy một chồng ba phiến vừa đủ để không đổ trên mép phiến thứ tư. Trọng tâm chung của ba phiến nằm đúng phía trên mép ấy. Phiến thứ tư có trọng tâm riêng, lùi vào $1$ mét. Ta đo mọi vị trí từ mép lùi vào. Trong bốn vật nặng bằng nhau, ba vật ở vị trí $0$, một vật ở vị trí $1$. Trung bình là $\frac{0+0+0+1}4=\frac14$. Trọng tâm chung của cả bốn lùi vào $\frac14$ mét, và phiến thứ tư được nhô ra đúng chừng ấy.

![Hình 3. Ba phiến trên có trọng tâm chung ở ngay trên mép phiến thứ tư. Trọng tâm phiến thứ tư lùi vào 1 mét. Trọng tâm của cả bốn lùi vào 1/4 mét.](figs/03-vi.svg)

Với $n$ phiến cũng vậy: trong $n$ vật nặng có một vật lùi vào $1$ mét, nên bậc nhô là $\frac1n$. Chồng $n$ phiến nhô ra tất cả

$$s_n=1+\frac12+\frac13+\cdots+\frac1n .$$

Chuỗi này gọi là **chuỗi điều hòa**. Câu hỏi bên sông giờ thành câu hỏi về các tổng riêng $s_n$, tức là các tổng ghi lại dọc đường: chúng có mãi mãi nằm dưới một con số nào đó không?

## Đếm theo bó

Đừng nhìn từng bậc. Hãy nhìn từng bó, bó sau có số bậc gấp đôi bó trước. Sau hai bậc đầu là hai bậc nữa, $\frac13+\frac14$. Cả hai ít nhất bằng $\frac14$, nên cộng lại ít nhất $\frac24$, tức là một nửa. Rồi đến bốn bậc, $\frac15+\frac16+\frac17+\frac18$. Bậc nào cũng ít nhất $\frac18$, nên cộng lại ít nhất $\frac48$, lại một nửa. Rồi đến tám bậc, mỗi bậc ít nhất $\frac1{16}$.

![Hình 4. Ba bó bậc nhô. Trong mỗi bó, chỉ cần lấy bậc thấp nhất nhân với số bậc là đã được một nửa.](figs/04-vi.svg)

| Bó | Số bậc | Bậc nhỏ nhất | Vậy ít nhất | Thật ra khoảng |
|---|---:|---:|---:|---:|
| 1/2 | 1 | 1/2 | 1/2 | 0,500 |
| 1/3 đến 1/4 | 2 | 1/4 | 1/2 | 0,583 |
| 1/5 đến 1/8 | 4 | 1/8 | 1/2 | 0,635 |
| 1/9 đến 1/16 | 8 | 1/16 | 1/2 | 0,663 |
| 1/17 đến 1/32 | 16 | 1/32 | 1/2 | 0,678 |

Từ dòng này sang dòng sau, bậc nhỏ nhất ngắn đi một nửa, nhưng số bậc lại gấp đôi. Bảng cứ thế kéo dài, và dòng nào cũng góp thêm nửa mét hoặc hơn. Bây giờ ta đếm đá. Phiến đầu tiên với bó thứ nhất là $2$ phiến. Thêm bó thứ hai là $4$, thêm bó thứ ba là $8$, vì bó nào cũng có số phiến bằng tất cả các phiến trước đó cộng lại. Vậy sau $k$ bó có $2^k$ phiến, và

$$s_{2^k}\ge1+\frac k2 .$$

Bạn cần $10$ mét ư? Lấy $18$ bó, được ít nhất $1+9=10$. Bạn muốn sang bên kia sông, hay bên kia biển? Cứ nói khoảng cách, tôi sẽ nói số bó. Ta nói chuỗi điều hòa **phân kỳ**, và các tổng riêng tiến ra vô cực.

::: {.verse}
**Luật của người thợ nề**

| Chồng này một phiến rồi hai,
| Thêm hai, thêm bốn, đếm hoài chưa thôi.
| Bó sau số phiến gấp đôi,
| Bậc tuy ngắn nửa, bù rồi vừa xong.
| Bó nào cũng nửa mét ròng,
| Có khi còn trội, chẳng hòng kém đi.
| Đừng xem một bậc làm gì,
| Gom thành từng bó, sông thì cũng qua.
:::

## Xa, mà chậm

"Thế thì xây sang tận bờ bên kia đi ạ," Oliver nói. Bác Dolsemm viết hóa đơn. Riêng cho $10$ mét đã là $12\,367$ phiến đá, và chồng đá ấy cao khoảng $618$ mét.

Các bó cũng cho biết vì sao chậm đến thế. Lần này ta chia bó khác đi, để các bó bắt đầu bằng $\frac12$, $\frac14$, $\frac18$. Bậc đứng đầu khi ấy là bậc lớn nhất của bó: $\frac12+\frac13$ không quá $\frac22$, còn $\frac14+\frac15+\frac16+\frac17$ không quá $\frac44$. Vậy mỗi bó góp không quá $1$ mét, trong khi số phiến đá gấp đôi. Muốn vượt $100$ mét, bạn cần ít nhất $2^{100}$ phiến, một số có $31$ chữ số. Sông rộng mấy chồng đá cũng với tới, chỉ hiềm thế gian không đủ đá.

Vì vậy, không bảng số nào, không máy tính nào trả lời được câu hỏi này bằng cách cộng. Sau một tỉ bậc, tổng riêng mới khoảng $21$, trông cứ như đã đứng yên.

## Bậc ngắn dần thì được việc gì?

Vậy chuyện các bậc tiến về $0$ là vô ích sao? Có ích chứ, nhưng theo chiều ngược lại. Giả sử một chuỗi có tổng $S$. Khi đó các tổng riêng gần $S$ đến mức bạn đòi, và ở lại đó. Hai tổng riêng liền nhau $s_{n-1}$ và $s_n$ cùng ở gần $S$, nên chúng gần nhau. Mà hiệu của chúng chính là số hạng $a_n$. Vậy nếu có tổng thì các số hạng phải tiến về $0$.

Ta được một tiêu chuẩn dùng rất nhanh, nhưng chỉ biết nói "không". Người ta gọi đó là điều kiện cần: thiếu thì chắc chắn không có tổng, đủ thì vẫn chưa biết.

| Các số hạng | Có tiến về 0? | Có tổng? |
|---|---|---|
| $\frac12,\frac23,\frac34,\ldots,\frac n{n+1},\ldots$ | Không, chúng tiến về 1 | Không, và tiêu chuẩn đã cho biết |
| $\frac12,\frac14,\frac18,\ldots$ | Có | Có, nhưng tiêu chuẩn không nói |
| $1,\frac12,\frac13,\ldots$ | Có | Không, và tiêu chuẩn chẳng hay biết |

## Alice hỏi các đoạn

Muốn có tiêu chuẩn biết nói "có", phải nhìn cả một đoạn dài. Một **đoạn** gồm mọi số hạng đứng sau số hạng thứ $n$, cho đến một số hạng nào đó về sau. Cộng cả đoạn lại thì được hiệu của hai tổng riêng. Nếu chuỗi có tổng, các tổng riêng về sau đều ở gần tổng ấy, nên mọi đoạn về sau đều nhỏ, dài bao nhiêu cũng nhỏ. Bây giờ nhìn đống đá. Đoạn từ $\frac1{n+1}$ đến $\frac1{2n}$ có $n$ số hạng, số nào cũng ít nhất $\frac1{2n}$, vậy cả đoạn ít nhất là một nửa, dù bắt đầu muộn đến đâu.

![Hình 5. Các tổng riêng của chuỗi điều hòa trên thước. Lần nào đoạn từ phiến n + 1 đến phiến 2n cũng dài ít nhất một nửa.](figs/05-vi.svg)

Vậy chuỗi điều hòa không có tổng. Mà xét theo đoạn thì còn nói "có" được nữa. Alice lấy các chặng $\frac12,\frac14,\frac18,\ldots$ rồi tung đồng xu cho từng chặng: ngửa thì đi tới, sấp thì đi lui. Đi như thế thì về đâu? Tất cả các chặng sau chặng thứ $n$ cộng lại, dấu nào cũng được, không bao giờ dài quá $\frac1{2^n}$. Bạn đòi đoạn nào cũng dưới $\frac1{100}$ ư? Sau chặng thứ bảy là được, vì $\frac1{2^7}=\frac1{128}$. Đòi dưới $\frac1{1000}$? Sau chặng thứ mười.

Trả lời được một lần chưa chứng minh được gì. Bạn đòi nhỏ đến đâu, tôi cũng phải chỉ ra được một chỗ mà từ đó về sau đoạn nào cũng nhỏ hơn mức ấy. Ở đây tôi làm được, vì $\frac1{2^n}$ xuống dưới mọi số dương. Khi đó các tổng riêng dồn lại sát nhau. Trục số không có lỗ hổng nào để chúng lọt xuống, nên phải có một số làm nơi chúng tìm về. Đó là **tiêu chuẩn Cauchy**. Đồng xu sấp ngửa ra sao thì chuyến đi của Alice cũng có tổng, dù chẳng ai biết trước tổng ấy là bao nhiêu. Còn chuyện trục số không có lỗ hổng là một tính chất của các số thực, ta mượn từ một chương trước.

## Đá thì liên quan gì đến ảnh dán?

Oliver sưu tập ảnh những cây cầu. Cuốn album có chỗ cho $50$ ảnh khác nhau, mỗi gói có một ảnh, ảnh nào cũng dễ gặp như nhau. Trung bình phải mua bao nhiêu gói thì đầy album?

Gói đầu tiên chắc chắn được việc. Đến cuối, khi chỉ thiếu một ảnh, thì $50$ gói mới có một gói được việc. Trong một nghìn gói có chừng $20$ gói được việc, và từ gói này đến gói kia trung bình cách nhau $50$ gói. Phải chờ lâu chừng ấy. Khi thiếu hai ảnh thì chờ $\frac{50}2$ gói, thiếu ba thì $\frac{50}3$, và tiếp tục như thế. Cộng lại được $50\,(1+\frac12+\cdots+\frac1{50})$, khoảng $225$ gói.

![Hình 6. Trung bình phải chờ bao nhiêu gói khi còn thiếu chừng ấy ảnh. Các cột bằng 50 lần các bậc của chồng đá.](figs/06-vi.svg)

Ở đây chuỗi điều hòa làm một việc không dính gì đến cầu. Chuỗi cho biết phải đợi bao lâu để trong nhiều thứ, thứ nào cũng đến ít nhất một lần. Và cho biết bà cô vẫn cho tiền mua ảnh sẽ hết kiên nhẫn vào lúc nào: riêng tấm cuối cùng đã tốn $50$ gói, hơn một phần năm của tất cả.

## Con đường đã đi

![Hình 7. Bậc nhỏ dần cho biết gì về tổng, và không cho biết gì.](figs/07-vi.svg)

Chiều tối, Alice viết vào mặt sau tờ hóa đơn:

::: {.verse}
**Mặt sau tờ hóa đơn**

| Dòng sau chẳng nhỏ về không,
| Thì đừng ngồi cộng, viển vông chẳng thành.
| Còn như về thật ngon lành,
| Mới là nửa chuyện, chưa rành ra sao.
| Đoạn sau, dài ngắn thế nào,
| Miễn thu nhỏ hết, tổng vào tay ta.
| Cứ còn đoạn lớn ló ra,
| Thì đừng tìm tổng, tìm là phí công.
:::

Bác Dolsemm gài bút chì lên tai. Bác bảo phần lớn hóa đơn đâu có dễ như chuyện đi nửa đường, chẳng ai đọc ra được tổng chính xác. Rồi bác viết một tờ mới: dòng đầu $1$, dòng thứ hai $\frac14$, dòng thứ ba $\frac19$, cứ như thế không có dòng cuối. Không ai gọi được tên cái tổng, vậy làm sao biết tờ hóa đơn ấy có tổng?

## Bí mật toán học

> **Số hạng.** Nếu $\displaystyle\sum_{k=1}^\infty a_k$ hội tụ thì $a_n=s_n-s_{n-1}\to0$. Vậy nếu các số hạng không tiến về $0$ thì chuỗi phân kỳ. Điều ngược lại không đúng.
>
> **Chuỗi điều hòa.** $\displaystyle\sum_{k=1}^\infty\frac1k$ phân kỳ, vì $s_{2^k}\ge1+\dfrac k2$ với mọi $k\ge0$.
>
> **Tiêu chuẩn Cauchy.** Một chuỗi số thực hội tụ khi và chỉ khi với mọi $\varepsilon>0$ có một $N$ sao cho $\lvert a_{n+1}+a_{n+2}+\cdots+a_m\rvert<\varepsilon$ với mọi $m>n\ge N$.

Ở đây $a_n$ là số hạng thứ $n$, còn $s_n$ là tổng của $n$ số hạng đầu. Mũi tên $\to0$ đọc là "tiến về $0$". Trong tiêu chuẩn Cauchy, $\varepsilon$ là mức nhỏ mà bạn đòi, $N$ là chỗ tôi chỉ ra sau khi bạn đã nói. Đoạn chỉ có một số hạng cho lại đúng khẳng định đầu tiên. Thứ tự các lời ở đây rất quan trọng: chọn $N$ trước, rồi điều kiện phải đúng cho các đoạn dài ngắn bất kỳ. Trong chuỗi điều hòa, đoạn mười số hạng thì nhỏ bao nhiêu cũng được, miễn là bắt đầu đủ muộn. Nhưng đoạn từ $n+1$ đến $2n$ càng về sau càng dài, và lúc nào cũng ít nhất là một nửa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số hạng tiến về $0$ | Hai tổng riêng liền nhau cùng ở gần một chỗ | Chỉ ra thật nhanh rằng chuỗi không có tổng |
| Chuỗi điều hòa | Những phiến đá phẳng trên sông | Nhắc rằng bước nhỏ vẫn đi được rất xa |
| Gom thành bó | Nhỏ đi một nửa, đông gấp đôi | Tìm ra sự tăng trưởng mà bảng số không cho thấy |
| Tiêu chuẩn Cauchy | Đoạn nào về sau cũng ngắn | Biết là có tổng mà chưa cần biết tổng |

## Thử nghĩ xem

1. Bác Dolsemm chỉ dùng các bậc $\frac12,\frac14,\frac16,\frac18,\ldots$, mẫu số toàn số chẵn. Chồng đá này có dừng lại ở đâu không?
2. Một chuỗi có các số hạng $\frac1{1000},\frac2{1001},\frac3{1002},\ldots$, tức là $\frac n{n+999}$. Mấy số đầu bé tí. Chuỗi có tổng không?
3. Oliver nói: "Trong chuỗi điều hòa, mọi đoạn mười số hạng đều tiến về $0$, vậy theo tiêu chuẩn Cauchy thì chuỗi có tổng." Sai ở đâu?

::: {.answers}
**Lời giải.** 1. Không. Mỗi bậc bằng một nửa bậc của chồng đá cũ, nên tổng riêng nào cũng bằng một nửa tổng riêng cũ. Một nửa của thứ vượt qua mọi giới hạn thì cũng vượt qua mọi giới hạn. Chỉ là chậm hơn: muốn quá $2$ mét phải dùng $31$ phiến, không phải $4$. 2. Không. Các số hạng tiến về $1$ chứ không về $0$. Mấy số đầu không có tiếng nói gì ở đây. 3. Tiêu chuẩn nói về mọi đoạn nằm sau $N$, dài bao nhiêu cũng tính. Đoạn mười số hạng thì đúng là tiến về $0$, vì không quá $\frac{10}n$. Nhưng đoạn từ $\frac1{n+1}$ đến $\frac1{2n}$ lúc nào cũng ít nhất là một nửa.
:::

## Ghi chú lịch sử

**Một chứng minh cũ từng thất lạc.** Chứng minh bằng cách gom bó là của học giả người Pháp Nicole Oresme, có từ khoảng năm 1350. Sau đó hình như không ai biết đến nữa, mãi sau thời Trung cổ mới xuất hiện lại. Năm 1650, ở Bologna, Pietro Mengoli in một cuốn sách cho thấy chuỗi điều hòa không có tổng. Ông gom từng ba bậc một, không gom thành những bó gấp đôi. Hai nhà giáo người Mỹ đã gom hai mươi chứng minh vào một bài báo, và đặt chứng minh của Oresme lên đầu. Chứng minh ấy chẳng cần gì hơn những thứ Alice có trên bờ sông: bó sau có số bậc gấp đôi bó trước, còn bậc nhỏ nhất thì ngắn đi một nửa.

*Nguồn: S. J. Kifowit và T. A. Stamps, "The Harmonic Series Diverges Again and Again", The AMATYC Review, 2006; J. J. O'Connor và E. F. Robertson, "Pietro Mengoli", MacTutor.*
