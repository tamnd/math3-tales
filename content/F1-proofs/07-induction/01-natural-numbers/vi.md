---
title: Ngọn đèn đầu và ngọn đèn kế
form: 2
quote: "Chưa có ai phàn nàn gì về bậc cuối cùng. Chúng tôi xem đó là một lời khen."
by: "Bác thợ đá, thư gửi ông giữ đèn"
---

Cả đời làm nghề, ông giữ đèn chưa lần nào làm xong việc. Sau nhà ông có một cầu thang đục vào vách đá, bậc nào cũng có một ngọn đèn, và tối nào ông cũng phải thắp hết. Mỗi ngọn mất hai phút. Một đêm mười hai tiếng có $720$ phút, nên đến lúc mặt trời mọc ông thắp được $360$ ngọn, rồi trời sáng và ông lại đi tắt từng ngọn.

Phía trên ông, các bậc vẫn còn tiếp. Cầu thang có bậc đầu tiên, đó là phiến đá phẳng dưới chân vách, mang số $0$. Sau mỗi bậc đều có một bậc kế, nên các bậc mang số $0$, $1$, $2$ và cứ thế tiếp tục. Đó là các *số tự nhiên* của chương này, không có số âm nào trong đó. Còn bậc cuối cùng thì chưa ai đục. Người ta từng đặt bác thợ đá làm một bậc như thế, và bác hỏi lại: để làm gì?

Ông giữ đèn đã ký một tờ giấy. Trong đó viết: "Mọi ngọn đèn đều phải cháy." Chữ "mọi" ấy làm ông mất ngủ suốt ba mươi năm. Làm sao biết chắc về mọi ngọn đèn, khi chẳng cuộc đời nào đủ dài để đến thăm hết?

## Bốn mươi ngọn đèn trong sổ

Tối đầu tiên đến chơi, Oliver cầm cuốn sổ đi theo sau ông giữ đèn. Đèn số $1$ cháy, cậu ghi lại. Đèn số $2$ cháy, đèn số $3$ cũng cháy. Đến đèn số $40$ thì cậu bị xóc hông, đành dừng lại và gập sổ. Bốn mươi ngọn đèn, không một ngoại lệ! Cậu ghi lên bìa: tất cả đều cháy. Ngay trên đầu cậu một bậc, đèn số $41$ vẫn tối.

![Hình 1. Oliver ở bậc 40. Trong sổ của cậu có bốn mươi ngọn đèn đang cháy. Ngọn kế tiếp không có trong sổ.](figs/01-vi.svg)

Giáo sư Abel lật cuốn sổ lại và viết vào bìa sau một quy tắc cũ. Lấy một số tự nhiên, nhân với chính số ấy, cộng thêm số ấy, rồi cộng $41$. Kết quả có phải là số nguyên tố không, tức là một số lớn hơn $1$ mà chỉ chia hết cho $1$ và cho chính mình?

| Số $n$ | $n\cdot n+n+41$ | Có phải số nguyên tố? |
|---:|---:|---|
| $0$ | $41$ | phải |
| $1$ | $43$ | phải |
| $2$ | $47$ | phải |
| $10$ | $151$ | phải |
| $39$ | $1601$ | phải |
| $40$ | $1681=41\cdot41$ | không phải |

Những dòng ở giữa cũng trả lời "phải". Một chương trình nhỏ đã thử hết các số từ $0$ đến $39$ cho cuốn sách này. Vậy là bốn mươi trường hợp tốt liền nhau, và trường hợp ngay sau đó thì hỏng. Những trường hợp tốt giúp ta đoán. Còn với trường hợp chưa ai xem, chúng không chứng minh được gì, mà ở đây thì lúc nào cũng còn một trường hợp như thế.

## Hộp diêm

Tối hôm sau, ông giữ đèn vừa thắp xong đèn số $7$ thì hộp diêm tuột khỏi tay. Hộp diêm nảy từng bậc xuống tận chân vách đá, và ông chạy theo. Thế là lần đầu tiên sau ba mươi năm, có một ngọn đèn trên cầu thang này được yên thân một mình, và Alice thì đứng ngay bên cạnh.

Ngọn đèn nào cũng có một cánh tay nhỏ bằng đồng, đầu gắn một mẩu bấc. Xưa nay ông giữ đèn vẫn dùng để treo mũ. Giờ thì đèn số $7$ nóng dần, và thanh đồng dãn ra. Sau ba phút, cánh tay cúi xuống, chạm vào đèn số $8$, và đèn số $8$ cháy. Rồi cánh tay của đèn số $8$ bắt đầu cựa quậy.

Ông giữ đèn chưa từng thấy chuyện này, vì lần nào ông cũng nhanh hơn một phút.

![Hình 2. Bản vẽ trong bếp ông giữ đèn. Trên đó không ghi số bậc nào, chỉ có "bậc này" và "bậc kế".](figs/02-vi.svg)

Trong bếp nhà ông có treo bản vẽ mà người ta theo đó làm ra tất cả các ngọn đèn. Trên bản vẽ có một ngọn đèn đang cháy, ngọn đèn kế, và cách cánh tay hoạt động. Không thấy ghi đó là ngọn thứ mấy. Vậy điều gì đọc được từ bản vẽ thì đúng cho từng ngọn đèn một, kể cả những ngọn sẽ chẳng bao giờ có ai đến thăm: *nếu ngọn này cháy thì ngọn kế được thắp.*

Vậy là ta đã có một nửa của một cách chứng minh điều gì đó cho mọi số tự nhiên. Nửa này, đi từ mỗi số sang số liền sau, gọi là **bước quy nạp**. Oliver thích chữ "bước", và cậu tưởng thế là đủ.

::: {.verse}
**Ba mươi năm**

| Ba mươi năm, lúc chiều rơi,
| Ông leo thắp mãi, sáng trời mới thôi.
| Tay đồng đem móc mũ chơi,
| Ông nào có biết đồng rồi sẽ cong.
| Một hôm diêm tuột, lăn vòng,
| Vắng ông, đèn cháy một dòng lên cao.
:::

## Bữa tối trong bóng đêm

Tối hôm sau nữa, Oliver bảo ông giữ đèn cứ đi ngủ. Ngọn nào cũng thắp ngọn kế, vậy thì còn ai phải leo nữa. Mọi người dọn bàn dưới chân cầu thang, ngồi chờ ánh sáng đi lên ngang qua đầu mình.

Trời tối hẳn. Họ lần theo mùi thơm mà tìm ra nồi xúp, còn Oliver thì phết bơ lên tay áo. Các cánh tay đồng đều tốt, không hỏng cái nào. Vậy sai ở đâu?

"Nếu ngọn này cháy thì ngọn kế được thắp." Câu ấy mở đầu bằng chữ *nếu*. Với một ngọn đèn không cháy, câu ấy chẳng hứa gì. Tối hôm đó không ngọn nào cháy, nên không cánh tay nào phải cử động, và cánh tay nào cũng đã giữ lời. Phải có ai đó thắp đèn số $0$.

Tối thứ tư, Oliver tự tay thắp đèn số $0$. Lần này các đèn từ số $0$ đến số $9$ cháy, còn phía trên thì tối om. Ở bậc $9$ là con mèo Euclid, ngồi chễm chệ trên cánh tay đồng ấm áp. Đã có mèo ngồi lên thì cánh tay nào cúi nổi.

Tối thứ năm, Alice đặt một cái đệm cạnh bếp lò, và Euclid dọn sang đó. Oliver lại thắp đèn số $0$. Ba mươi phút sau, đèn số $10$ cháy, và họ đứng nhìn ánh sáng leo dần lên vách đá cho đến khi nhỏ quá không thấy nữa.

| Buổi tối | Đèn số $0$ có được thắp? | Cánh tay nào cũng tốt? | Những đèn được thắp sáng |
|---|---|---|---|
| Tối thứ ba | không | có | không ngọn nào |
| Tối thứ tư | có | trừ cánh tay của đèn số $9$ | từ $0$ đến $9$ |
| Tối thứ năm | có | có | mọi ngọn |

![Hình 3. Ba buổi tối trên cầu thang. Phải có đủ cả hai, ngọn đầu tiên và mọi cánh tay, thì ánh sáng mới đi mãi được.](figs/03-vi.svg)

Chứng minh bằng **quy nạp** gồm đúng hai phần ấy: chỉ ra trường hợp đầu tiên, và đưa ra một lý do dẫn từ mỗi trường hợp sang trường hợp kế. Muốn biết ngọn đèn đầu có cháy không thì đến đó mà xem. Các cánh tay thì không ai đi xem hết được, nhưng bản vẽ cho biết vì sao cái nào cũng hoạt động.

Ánh sáng đi cũng mất thời gian. Đèn số $5000$ đến lượt sau $5000\cdot3=15\,000$ phút, tức là hơn mười ngày, nên từ đó ông giữ đèn để đèn cháy cả ban ngày. Còn nếu thay đèn bằng những câu nói thì chẳng ai phải chờ.

## Mỗi bậc một câu nói

Làm sao treo một câu nói lên một bậc? Ta nói về số $n$ một điều gì đó, hoặc đúng hoặc sai, rồi treo câu ấy ở bậc $n$. Câu nào đúng thì đèn ở bậc ấy cháy. Một câu như thế, trong toán học gọi là *mệnh đề*, và khi ta muốn chứng minh thì gọi là *khẳng định*.

Đây là câu của Oliver. Cậu có một viên kẹo, và mỗi ngày lại có người nhân đôi số kẹo của cậu. Sau $n$ ngày cậu có $2^n$ viên, nghĩa là bắt đầu từ số $1$ rồi gấp đôi $n$ lần. Cậu bảo rằng sau $n$ ngày mình có ít nhất $n+1$ viên.

| Số ngày $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| Số kẹo $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
| Số đã hứa, $n+1$ | $1$ | $2$ | $3$ | $4$ | $5$ |

Năm trường hợp tốt chưa phải là chứng minh. Đèn số $0$ cháy, vì $1$ thì ít nhất cũng bằng $1$.

Về cánh tay, trước hết hãy xem ngày thứ ba. Có $8$ viên kẹo, tức là ít nhất $4$. Gấp đôi lên thì được ít nhất hai lần $4$, tức là $8$, mà ngày thứ tư chỉ hứa có $5$. Bây giờ bỏ con số đi: gọi $k$ là một ngày nào đó. *Nếu* ngày ấy có ít nhất $k+1$ viên thì hôm sau có ít nhất $2(k+1)$ viên. Đó là $k+2$ rồi thêm $k$ nữa, nên không bao giờ ít hơn $k+2$:

$$2^{k+1}=2\cdot2^k\ \ge\ 2(k+1)=(k+2)+k\ \ge\ k+2.$$

Dấu $\ge$ đọc là "ít nhất bằng", hay "lớn hơn hoặc bằng".

![Hình 4. Cánh tay trong câu nói của Oliver. Các thanh phía trên là điều ta được dùng, các thanh phía dưới là điều ta cần.](figs/04-vi.svg)

Đèn số $0$ cháy, và cánh tay hoạt động với mọi $k$, nên câu nói đúng với mọi số tự nhiên.

Đến đây Alice thấy ngờ ngợ. *Chẳng phải ta vừa dùng chính điều đang muốn chứng minh hay sao?* Điều ta muốn là cho mọi ngày. Điều ta dùng chỉ cho một ngày $k$, và đứng sau chữ "nếu". Ta chỉ nói chuyện gì xảy ra với ngọn kế trong trường hợp đèn số $k$ cháy. Phần "nếu" này gọi là **giả thiết quy nạp**, còn việc xem ngọn đèn đầu tiên gọi là **bước cơ sở**.

## Ánh sáng bắt đầu từ đâu

Oliver liền hứa nhiều hơn: sau $n$ ngày cậu có *nhiều hơn* $2n$ viên kẹo. Đèn số $0$ cháy, vì $1$ lớn hơn $0$. Nhưng ngày $1$ có $2$ viên, mà $2$ thì không lớn hơn $2$. Vậy đèn số $0$ cháy mà đèn số $1$ không cháy: cánh tay giữa hai ngọn ấy bị gãy.

Mọi cánh tay khác đều tốt. Nếu $2^k$ lớn hơn $2k$ thì gấp đôi lên sẽ lớn hơn $4k$, mà $4k=2k+2k$ ít nhất bằng $2k+2$ khi $k$ ít nhất bằng $1$. Nhưng cánh tay của đèn số $1$ và đèn số $2$ không có lửa để trao, vì $4$ cũng không lớn hơn $4$. Ngày $3$ có $8$ viên, lớn hơn $6$. Ngọn này ta thắp được bằng tay, và từ đó ánh sáng cứ đi tiếp.

![Hình 5. Lời hứa thứ hai của Oliver. Cánh tay từ số 0 sang số 1 bị gãy. Cánh tay của đèn số 1 và số 2 vẫn tốt, nhưng hai ngọn ấy tối. Từ số 3 trở lên, đèn nào cũng được thắp sáng.](figs/05-vi.svg)

Vậy có thể thắp ngọn đầu ở một bậc cao hơn. Khi ấy ta biết câu nói đúng từ bậc đó trở lên, còn những bậc bên dưới thì phải tự đi xem.

Và đây là chứng minh của một điều sai. *Mọi số tự nhiên đều bằng số liền sau. Vì nếu $k=k+1$ thì cộng $1$ vào hai vế, ta được $k+1=k+2$. Cứ thế, điều này truyền từ mỗi số sang số liền sau.* Lỗi nằm ở đâu?

Cánh tay thì tốt: nếu đẳng thức thứ nhất đúng thì đẳng thức thứ hai cũng đúng. Nhưng thiếu dòng về ngọn đèn đầu tiên, và dòng ấy không viết được, vì $0=1$ là sai.

## Ánh sáng có đến khắp nơi không?

Có một điều nãy giờ ta đã tin mà không hỏi. Làm sao biết không có bậc nào bị bỏ sót? Ta biết, vì ta hiểu số tự nhiên là như vậy: bắt đầu từ số $0$, cứ đi sang số liền sau đủ nhiều lần thì gặp được bất cứ số nào. Ở Chương 11 người ta sẽ dựng nên các số, và tính chất này được xây sẵn vào trong.

Không phải tập hợp số nào cũng như thế. Giả sử trên vách đá còn treo một cầu thang thứ hai, với các bậc $\frac12$, $1\frac12$, $2\frac12$ và cứ thế tiếp tục. Các cánh tay ở đó cũng tốt. Đèn số $0$ cháy, vậy mà bên ấy chẳng bao giờ có gì xảy ra, vì không có lối nào từ số $0$ sang.

![Hình 6. Cầu thang thứ hai cũng có những cánh tay tốt. Nhưng từ bậc 0 không có cánh tay nào vươn sang đó.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Cái gì dựa vào cái gì. Hai điều ta phải lo, điều thứ ba thì có sẵn trong các số tự nhiên.](figs/07-vi.svg)

Suốt ba mươi năm, chữ "mọi" làm ông giữ đèn lo sợ. Bây giờ ông đã biết cách giữ lời hứa, với một que diêm và một bản vẽ tốt.

::: {.verse}
**Hai điều**

| Ngọn này thắp ngọn kế bên,
| Tay nào cũng tốt, mà quên ngọn đầu,
| Thì đêm vẫn tối một màu,
| Xúp thơm ngay đó, biết đâu mà tìm.
| Ngọn đầu đã bén que diêm,
| Mà mèo ngồi xuống, sáng liền dừng chân.
| Đủ hai điều ấy một lần,
| Bậc nào ánh sáng cũng dần tới nơi.
:::

Ông giữ đèn ngủ đến trưa. Rồi ông ra ngồi ở bậc thứ ba, tay không cầm diêm, và lần đầu tiên ông ngắm chính cái cầu thang. Cầu thang xếp bằng những khối đá vuông: ở bậc $1$ có một khối, ở bậc $2$ có hai khối, ở bậc $3$ có ba khối. Cầu thang lên đến bậc $100$ thì có bao nhiêu khối đá, và có nhất thiết phải đếm không?

## Bí mật toán học

> **Quy nạp toán học.** Với mỗi số tự nhiên $n=0,1,2,\dots$, cho $P(n)$ là một mệnh đề, hoặc đúng hoặc sai. Giả sử
>
> 1. $P(0)$ đúng (bước cơ sở), và
> 2. với mỗi số tự nhiên $k$: nếu $P(k)$ đúng thì $P(k+1)$ đúng (bước quy nạp).
>
> Khi đó $P(n)$ đúng với mọi số tự nhiên $n$.
>
> **Bắt đầu ở chỗ khác.** Nếu $P(m)$ đúng và bước quy nạp thực hiện được với mỗi $k\ge m$ thì $P(n)$ đúng với mọi $n\ge m$.
>
> **Vì sao.** Nếu một tập hợp $S$ các số tự nhiên chứa số $0$, và hễ chứa một số thì chứa cả số liền sau, thì $S$ chứa mọi số tự nhiên. Hãy lấy $S$ gồm những số $n$ mà $P(n)$ đúng.

$P(n)$ đọc là "P của $n$", tức là câu nói treo ở bậc $n$. Chữ $k$ chỉ một bậc nào đó mà ta không biết là bậc nào. Tính chất trong phần "Vì sao" là của chính các số tự nhiên. Trong sách này, đó là điểm xuất phát, và chương này không chứng minh tính chất ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhiều trường hợp tốt | Bốn mươi ngọn đèn trong sổ, và ngọn kế thì tối | Để đoán, chứ không chứng minh được chữ "mọi" |
| Bước cơ sở | Que diêm ở đèn số $0$ | Có một điều đúng thật, không còn là "nếu" |
| Bước quy nạp | Một bản vẽ cho mọi ngọn đèn | Một lý do thay cho vô số lần thử |
| Giả thiết quy nạp | Chữ "nếu" trên bản vẽ | Cho phép dùng bậc $k$ trên đường sang bậc $k+1$ |
| Bắt đầu ở chỗ khác | Que diêm ở đèn số $3$ | Dùng khi câu chỉ sai ở vài số nhỏ |
| Không bậc nào bị bỏ sót | Cầu thang thứ hai cứ tối mãi | Cho biết vì sao với số tự nhiên thì làm được như vậy |

## Thử nghĩ xem

1. Hãy chứng tỏ rằng $3^n$ ít nhất bằng $2n+1$ với mọi số tự nhiên $n$. Ngọn đèn đầu là gì, cánh tay là gì?
2. Một người bạn đã thử một khẳng định với các số từ $0$ đến một triệu. Lần nào cũng đúng. Bạn ấy biết được gì, và còn thiếu gì?
3. Mọi cánh tay đều tốt, và có người chỉ thắp đèn số $5$. Cuối cùng những đèn nào cháy? Với một câu nói đúng khi $n=5$, điều đó có nghĩa là gì?

::: {.answers}
**Lời giải.** 1. Ngọn đèn đầu: $3^0=1$ và $2\cdot0+1=1$. Cánh tay: nếu $3^k$ ít nhất bằng $2k+1$ thì gấp ba lên sẽ ít nhất bằng $6k+3$, mà số này ít nhất bằng $2k+3$, chính là điều phải có cho $k+1$. 2. Khẳng định đúng với $1\,000\,001$ số ấy, và đó là một phỏng đoán tốt cho các số còn lại. Còn thiếu một lý do dẫn từ mỗi số sang số liền sau. 3. Đèn số $5$ và mọi đèn phía trên đều cháy. Nếu bước quy nạp thực hiện được với mỗi $k\ge5$ thì câu nói đúng từ $5$ trở đi. Về các số $0$, $1$, $2$, $3$ và $4$ thì ta chưa biết gì.
:::

## Ghi chú lịch sử

**Cái tên nhắc cho có.** Cách chứng minh này ra đời trước khi có tên. Năm 1838, Augustus De Morgan viết mục "Induction (Mathematics)" cho bộ bách khoa *Penny Cyclopaedia*. Trong bài ấy ông đề nghị gọi là "quy nạp liên tiếp". Ông cũng dùng cụm từ "quy nạp toán học", nhưng chỉ nhắc qua, và chính cái tên thứ hai này còn lại đến nay. Ở Đức, người ta quen gọi là "quy nạp đầy đủ", từ khi Richard Dedekind dùng tên ấy trong một bài báo năm 1887. Tên nào cũng có chữ "quy nạp", mà chữ ấy vốn chỉ đúng việc Oliver đã làm với cuốn sổ: xem nhiều trường hợp rồi đoán ra quy tắc. Cách chứng minh bằng ngọn đèn đầu và cánh tay là một việc khác.

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (M)", MacTutor History of Mathematics Archive.*

**Một dòng thác.** Nhà toán học Pháp Henri Poincaré tự hỏi vì sao một chứng minh có thể nói về mọi số cùng một lúc. Ông viết các suy luận nhỏ dòng này dưới dòng kia. Định lý đúng với số $1$. Nếu đúng với $1$ thì đúng với $2$, vậy đúng với $2$. Nếu đúng với $2$ thì đúng với $3$, và cứ thế. Ông bảo chúng xếp thành một dòng thác, "nếu bạn cho phép tôi nói như vậy". Đi xuống theo lối ấy xa bao nhiêu cũng được, nhưng không bao giờ hết các số. Song các dòng có chữ "nếu" đều cùng một dạng, nên một câu có thể thay cho tất cả, và cái dãy vô tận ấy rút lại còn "một câu vài dòng".

*Nguồn: Henri Poincaré, Science and Hypothesis, Phần I, Chương I, trong The Foundations of Science, bản tiếng Anh của George Bruce Halsted, Project Gutenberg.*
