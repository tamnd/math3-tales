---
title: Năm tấm biển
form: 2
quote: "Thuê tôi viết gì tôi viết nấy. Muốn viết sự thật thì trả thêm."
by: "Bà thợ kẻ biển của thị trấn sương mù"
---

Hội đồng thị trấn vừa quyết định tiết kiệm sơn. Có năm cánh cổng, cổng nào cũng treo một tấm biển nói rằng con cọp có lẽ không ở đây. Năm tấm biển viết cùng một câu thì tốn gấp năm lần một tấm. Thế là hội đồng đặt làm một tấm thật to treo giữa quảng trường, với dòng chữ: "Con cọp có lẽ không ở nơi nào trong năm nơi."

Bà thợ kẻ biển mang mấy hộp sơn và một tấm ván trống đến khách sạn. Bà nhỏ người, ăn công theo từng chữ, nên bà chẳng có gì phải chê những câu dài. Nhưng cả năm tấm biển cũ đều do tay bà viết, và tấm thứ sáu này có điều gì đó làm cây cọ của bà khựng lại.

"Năm lần nói thật," cậu Oliver bảo, "gộp lại chẳng lẽ không thật được một lần."

Cô bé Alice xin mượn tấm ván. Cô chỉ muốn vẽ lên mặt sau.

## Một tấm biển hứa điều gì

Ở thị trấn này, chỉ điều có xác suất trên một nửa mới được viết là *có lẽ*. Alice vẽ một dải dài đúng $1$ và cắt thành năm mảnh, mỗi mảnh cho một nơi mà đêm nay con cọp có thể đến. Các mảnh thật ra dài bao nhiêu? Chưa ai hỏi con cọp cả. Thị trấn chỉ biết có thế này: các mảnh lấp đầy dải, và không mảnh nào dài tới một nửa.

![Hình 1. Dải của con cọp. Độ dài các mảnh là do ta bịa ra, và chỉ có hai điều đáng kể: chúng lấp đầy dải, và mảnh nào cũng ngắn hơn một nửa.](figs/01-vi.svg)

Tấm biển ở khu vườn nói về biến cố đối, tức là phần dải còn lại khi bỏ mảnh đầu tiên. Con cọp ở trong vườn hoặc không ở trong vườn, và không bao giờ cả hai. Vậy hai xác suất ấy có tổng bằng $1$, và tấm biển giữ phần còn lại:

$$\mathbb P(\text{không ở vườn})=1-\mathbb P(\text{ở vườn})>\tfrac12 .$$

Với tấm biển nào cũng vậy. Không ai nói gian, và chữ *có lẽ* đặt đúng chỗ ở cả năm cánh cổng. Các điều luật trên tường không nhắc đến biến cố đối. Ta suy ra xác suất của nó bằng cách cộng hai mảnh xung khắc.

Còn suy ra được nữa. Giả sử con cọp ở trong vườn. Khi ấy con cọp cũng *ở trong vườn hoặc ở quán trà*. Biến cố sau gồm biến cố trước và thêm một mảnh, mà theo điều luật thứ nhất thì không mảnh nào nhẹ hơn $0$. Vậy biến cố lớn hơn có xác suất ít nhất bằng biến cố nhỏ hơn.

## Gộp các tấm biển lại

"Giờ thử hai tấm xem," bà thợ kẻ biển nói. "Vườn *và* quán trà. Có lẽ con cọp không ở vườn, cũng chẳng ở quán trà?"

Phải bỏ cả hai mảnh đi rồi nhìn phần còn lại. Với những độ dài vừa bịa thì tính được ngay.

| Các tấm biển phải cùng đúng | Bỏ đi | Còn lại | *Có lẽ*? |
|---|---:|---:|---|
| vườn | 0,30 | 0,70 | được |
| vườn, quán trà | 0,55 | 0,45 | không |
| vườn, quán trà, gác diều | 0,75 | 0,25 | không |
| bốn tấm đầu | 0,90 | 0,10 | không |
| cả năm tấm | 1,00 | 0,00 | không bao giờ |

Hỏi riêng thì tấm nào cũng giữ lời. Hỏi chung thì mỗi tấm lấy đi mảnh của mình, đến tấm thứ năm là hết sạch. Thật ra sáng nào cũng vậy, trong năm câu *con cọp không ở đây* có bốn câu đúng và một câu sai.

Nếu các độ dài khác đi thì những con số ở giữa bảng cũng khác, nhưng dòng cuối vẫn thế. Cả năm tấm cùng đúng có xác suất $0$, vì con cọp phải ở một nơi nào đó. Còn bốn tấm? Bốn tấm chỉ cùng đúng khi con cọp ở nơi thứ năm, mà điều này có xác suất dưới một nửa. Vậy con cọp thích chỗ nào thì thích, một tấm biển nói về bốn nơi cũng không được phép viết chữ *có lẽ*.

![Hình 2. Mỗi tấm biển thêm vào lại lấy đi mảnh của mình. Phần còn lại ngắn hơn một nửa thì không được nói *có lẽ* nữa.](figs/02-vi.svg)

Bà thợ kẻ biển đậy nắp hộp sơn dành cho chữ *không nơi nào*.

## Mặt sáu chắc chắn phải ra

Nhưng cá cược thì bà vẫn cá. Ở thị trấn này ai mà chẳng cá. Trên bàn ông Bodmur có sáu con xúc xắc trong một cái cốc, và bà hỏi Oliver có dám không: bà gieo cả sáu con, nếu có ít nhất một mặt 6 thì cậu rửa cọ cho bà.

Oliver giấu tay dưới gầm bàn để tính. Một con ra mặt 6 với xác suất $\tfrac16$. Sáu con, sáu lần $\tfrac16$, vậy là $1$. Thế nào cũng có mặt 6! Cậu sắp từ chối. Rồi cậu chợt nghĩ, bảy con thì sao?

| Số xúc xắc | Oliver cộng được | Xác suất đúng của ít nhất một mặt 6 |
|---:|---:|---:|
| 1 | 0,167 | 0,167 |
| 2 | 0,333 | 0,306 |
| 4 | 0,667 | 0,518 |
| 6 | 1,000 | 0,665 |
| 7 | 1,167 | 0,721 |

Bảy con thì hơn cả chắc chắn, mà bức tường ở sảnh không cho phép điều đó. Thật ra với hai con đã sai rồi. *Con thứ nhất ra mặt 6* và *con thứ hai ra mặt 6* không xung khắc. Khi cả hai cùng ra 6, ô $(6,6)$ bị đếm hai lần, và chuyện này ta đã một lần trả giá ở trạm hải quan. Phải bớt đi một lần: $\tfrac16+\tfrac16-\tfrac1{36}=\tfrac{11}{36}\approx0{,}306$.

![Hình 3. Hai con xúc xắc. Hàng và cột có một ô chung, nên gộp lại có 11 ô chứ không phải 12.](figs/03-vi.svg)

Với sáu con thì có rất nhiều phần chung như vậy, chung của hai con, của ba con, cho đến trường hợp cả sáu con cùng ra 6. Cứ cộng vào bớt ra thì đến tối cũng chưa xong. Alice chuyển sang biến cố đối. Biến cố đối của *ít nhất một mặt 6* là *không có mặt 6 nào*, và đó là một biến cố dễ tính. Mỗi con trượt với xác suất $\tfrac56$. Hai con cùng trượt thì sao? Ở Hình 3, con thứ nhất trượt trong năm hàng trên sáu hàng, con thứ hai trượt trong năm cột trên sáu cột. Còn lại $5\cdot5=25$ ô trong $36$ ô, mà $\tfrac{25}{36}=\tfrac56\cdot\tfrac56$. Vậy ta nhân. Thêm một con nữa thì trong những lần gieo chưa có mặt 6, năm phần sáu vẫn chưa có, nếu không con nào nghe ngóng con nào. Khi ấy cả sáu cùng trượt với xác suất $\left(\tfrac56\right)^6\approx0{,}335$. Vậy có ít nhất một mặt 6 với xác suất

$$1-\left(\tfrac56\right)^6\approx0{,}665 .$$

Còn lâu mới chắc chắn, nhưng vẫn lợi cho bà thợ. Oliver lễ phép xin thôi.

## Năm mươi ngọn đèn

Vậy phép cộng của Oliver có vô dụng không? Ông Bodmur chắp tay sau lưng nghe nãy giờ. Ông cũng có một mối lo. Dọc con đường ra năm cánh cổng có năm mươi ngọn đèn, và trung bình một nghìn đêm thì mỗi ngọn tắt một đêm: xác suất $0{,}001$. Xác suất để đêm nay có ít nhất một ngọn tắt là bao nhiêu? Ông muốn làm như Alice, nhân năm mươi xác suất đèn sáng với nhau. Nhưng ông không biết các ngọn đèn của mình có nghe ngóng nhau không. Có mấy ngọn mắc chung một đường dây.

Chính lúc này phép cộng của Oliver lại quý. Năm mươi lần $0{,}001$ là $0{,}05$, và xác suất ấy **không thể lớn hơn $0{,}05$**, dù dây mắc kiểu gì.

Vì sao? Hãy đi dọc con đường và dừng lại ở ngọn đèn tắt đầu tiên. *Ngọn tắt đầu tiên là ngọn số $1$*, *là ngọn số $2$*, vân vân: các biến cố này xung khắc từng đôi, vì mỗi đêm chỉ có một ngọn tắt đầu tiên. Gộp chúng lại thì được *có ít nhất một ngọn tắt*. Vậy ở đây được phép cộng. Mà hễ *ngọn tắt đầu tiên là ngọn số $k$* thì ngọn số $k$ tắt. Vậy xác suất của mảnh ấy không lớn hơn xác suất của *ngọn số $k$ tắt*, tức là $0{,}001$. Do đó xác suất đúng không vượt quá tổng của cả năm mươi xác suất.

![Hình 4. Năm đêm và sáu ngọn đèn, ngọn tắt được tô kín. Mỗi đêm chỉ tính ngọn tắt đầu tiên, nên không đêm nào bị tính hai lần.](figs/04-vi.svg)

| Đèn mắc thế nào | Xác suất có ít nhất một ngọn tắt |
|---|---:|
| Chung một dây, tắt thì tắt cả loạt | 0,001 |
| Ngọn nào biết ngọn nấy, không phụ thuộc nhau | khoảng 0,0488 |
| Không đêm nào có hai ngọn cùng tắt | 0,05 |

Ba kiểu mắc dây cho ba con số khác nhau, và cả ba đều không vượt quá cùng một mức. Tổng các xác suất là mức cao nhất mà phép *hoặc* có thể đạt tới. Phép *hoặc* đạt đúng mức ấy khi các biến cố xung khắc từng đôi. Còn nếu tổng bằng $1$ hoặc hơn, như với sáu con xúc xắc của Oliver, thì ta chẳng biết thêm được gì.

Xoay ngược lại thì ta có một quy tắc cho các tấm biển. Có hai tấm biển, tấm này đúng với xác suất $0{,}9$, tấm kia với xác suất $0{,}8$. Ít nhất một tấm sai với xác suất không quá $0{,}1+0{,}2=0{,}3$, vậy cả hai cùng đúng với xác suất ít nhất $0{,}7$. Càng nhiều tấm biển thì mức ít nhất ấy càng nhỏ, đến khi bằng $0$ hoặc âm thì chẳng còn cho biết gì.

![Hình 5. Tổng của Oliver xuyên thẳng qua trần nhà. Xác suất đúng thì uốn cong bên dưới.](figs/05-vi.svg)

::: {.verse}
**Hội đồng tiết kiệm sơn**

| Hội đồng tiếc mấy hộp sơn:
| Thôi năm tấm biển, viết dồn một câu.
| Bà rằng: gộp thế được đâu,
| Từng câu đúng cả, cùng nhau thì sai.
| Sơn xong một tấm thật dài:
| Cọp trong năm chốn, nhớ cài cổng nghe.
:::

## Con đường đã đi

![Hình 6. Ba điều luật trên tường và những gì hôm nay suy ra được.](figs/06-vi.svg)

Rốt cuộc hội đồng vẫn có tấm biển lớn. Tấm biển treo giữa quảng trường, viết rằng: *Con cọp đang ở một trong năm nơi.* Câu ấy có xác suất $1$ và rẻ hơn năm tấm biển cộng lại.

Tối hôm ấy, cốc xúc xắc vẫn còn trước mặt Oliver. Bốn con thì có mặt 6 với xác suất $0{,}518$, sáu con thì $0{,}665$, bảy con thì $0{,}721$. Thêm con nào cũng tăng, mà không bao giờ tới $1$. Nhưng nếu có người cứ gieo mãi không nghỉ thì thế nào rồi cũng ra mặt 6, ai chẳng nói vậy. Điều đó có chắc chắn không? Trong bảng, xác suất không bao giờ tới $1$. Vậy phần còn thiếu lấy ở đâu ra?

## Bí mật toán học

> Cho các biến cố $A,B,A_1,A_2,\dots$ Từ ba điều luật suy ra:
>
> **Biến cố đối.** $\mathbb P(A^{\mathsf c})=1-\mathbb P(A)$.
>
> **Biến cố lớn hơn.** Nếu $A\subseteq B$ thì $\mathbb P(A)\le\mathbb P(B)$ và $\mathbb P(B\setminus A)=\mathbb P(B)-\mathbb P(A)$. Vậy không xác suất nào vượt quá $1$.
>
> **Phép hoặc, tức công thức cộng xác suất.** $\mathbb P(A\cup B)=\mathbb P(A)+\mathbb P(B)-\mathbb P(A\cap B)$.
>
> Với ba biến cố thì cộng ba xác suất, trừ ba phần chung của từng đôi, rồi cộng lại phần chung của cả ba. Kết quả nào thuộc cả ba biến cố thì đã được cộng ba lần và trừ ba lần, nên còn thiếu một lần.
>
> **Bất đẳng thức Boole.** $\mathbb P(A_1\cup A_2\cup\cdots)\le\mathbb P(A_1)+\mathbb P(A_2)+\cdots$, cho hữu hạn biến cố và cho cả danh sách vô hạn.
>
> **Phép và.** $\mathbb P(A\cap B)\ge\mathbb P(A)+\mathbb P(B)-1$.
>
> *Vì sao có bất đẳng thức Boole:* gọi $B_k$ là biến cố *$A_k$ xảy ra và không biến cố nào trong $A_1,\dots,A_{k-1}$ xảy ra*. Các $B_k$ xung khắc từng đôi, có cùng hợp với các $A_k$, và $\mathbb P(B_k)\le\mathbb P(A_k)$.

Cách đọc các ký hiệu: $A\subseteq B$ nghĩa là *hễ $A$ xảy ra thì $B$ cũng xảy ra*. $B\setminus A$ là phần có trong $B$ mà không có trong $A$. Công thức cho phép *hoặc* với phần chung bị trừ đi gọi là nguyên lý bù trừ. Bất đẳng thức Boole không hỏi các biến cố có phụ thuộc nhau hay không. Con số $1-\left(\tfrac56\right)^6$ thì có: ta đã giả định rằng không con xúc xắc nào nghe ngóng con khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biến cố đối | Dải giấy bị bỏ một mảnh | Tính xác suất của *ít nhất một* |
| Biến cố lớn hơn | Vườn, và vườn hoặc quán trà | So hai xác suất mà không cần biết số |
| Nguyên lý bù trừ | Ô (6,6) bị đếm hai lần | Cộng những biến cố có phần chung |
| Bất đẳng thức Boole | Ngọn đèn tắt đầu tiên trên đường | Có mức trần mà không cần xem dây mắc |
| Phép và của nhiều lời hứa | Các tấm biển lần lượt gộp lại | Thấy chữ *có lẽ* hao dần |

## Thử nghĩ xem

1. Trong các số từ $1$ đến $30$, có bao nhiêu số chia hết cho $2$, cho $3$ hoặc cho $5$? Hãy cộng, trừ, rồi đếm phần chung của cả ba.
2. Một danh sách có một trăm câu, câu nào cũng đúng với xác suất $0{,}99$. Bất đẳng thức Boole nói gì về xác suất để cả trăm câu cùng đúng?
3. Trong một trăm vị khách có bảy mươi người uống trà và sáu mươi người uống cà phê. Ít nhất bao nhiêu người uống cả hai? Nhiều nhất là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Có $15$, $10$ và $6$ số. Các phần chung của từng đôi có $5$, $3$ và $2$ số, và số $30$ có mặt ở cả ba. Vậy $15+10+6-5-3-2+1=22$. 2. Mỗi câu sai với xác suất $0{,}01$, một trăm số như thế có tổng $1$. Vậy bất đẳng thức chỉ nói rằng xác suất có ít nhất một câu sai không quá $1$, mà điều đó ta biết sẵn rồi. Với *cả trăm câu cùng đúng* thì nó cho mức ít nhất là $1-1=0$, cũng chẳng giúp gì. Nếu các câu không phụ thuộc nhau thì tất cả cùng đúng với xác suất $0{,}99^{100}\approx0{,}366$. 3. Ít nhất $70+60-100=30$ người, vì chỉ có một trăm vị khách. Nhiều nhất $60$ người, khi ai uống cà phê cũng uống cả trà.
:::

## Ghi chú lịch sử

**Ông Pepys hỏi ông Newton.** Tháng 11 năm 1693, Samuel Pepys hỏi Isaac Newton xem trong ba việc sau việc nào dễ nhất: được ít nhất một mặt 6 với sáu con xúc xắc, ít nhất hai mặt 6 với mười hai con, hay ít nhất ba mặt 6 với mười tám con. Pepys vốn nghĩ là việc thứ ba. Qua ba lá thư, Newton trả lời rằng đó là việc thứ nhất. Phép đếm chính xác của ông cho hai việc đầu là đúng, và ngày nay ta viết ba xác suất là $0{,}665$, $0{,}619$ và $0{,}597$. Ông còn đưa ra một lý lẽ ngắn không cần đếm, và lý lẽ ấy sai, như Stephen Stigler chỉ ra năm 2006. Nếu lý lẽ ấy đúng thì nó phải đúng cả với vài loại xúc xắc lệch, mà ở đó câu trả lời lại khác.

*Nguồn: Stephen M. Stigler, "Isaac Newton as a Probabilist", Statistical Science 21 (2006), 400-403, arXiv math/0701089.*

**Một khả năng nghiêm trọng.** Tháng 3 năm 1951, một báo cáo gửi chính phủ Hoa Kỳ viết rằng việc Nam Tư bị tấn công trong năm ấy "phải được coi là một khả năng nghiêm trọng". Sherman Kent là một trong những người soạn báo cáo. Khi có người hỏi câu ấy là mấy phần mấy, ông đáp chừng $65$ phần có, $35$ phần không. Người đọc thì đã hiểu là thấp hơn nhiều. Kent bèn hỏi các đồng nghiệp, những người đều đã tán thành câu văn. Người thấp nhất nghĩ đến khoảng $20$ phần có, $80$ phần không, người cao nhất thì ngược lại. Thị trấn sương mù ghi một con số bên cạnh chữ *có lẽ*, và câu chuyện này cho thấy con số ấy dùng để làm gì.

*Nguồn: Sherman Kent, "Words of Estimative Probability", Studies in Intelligence, trên cia.gov.*
