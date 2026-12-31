---
title: Điều đồng xu không biết
form: 2
quote: "Nghe nói tôi đã ngửa năm lần liền. Chắc lúc ấy tôi đang nhìn đi chỗ khác."
by: "Một đồng xu thật thà"
---

Thứ Hai và thứ Sáu chưa từng được giới thiệu với nhau. Khi thứ Sáu bước vào ở đầu này của tuần thì thứ Hai đã ra khỏi đầu kia từ lâu. Vậy mà suốt đời, bà của bác nông dân vẫn nói: thứ Hai gió tây thì thứ Sáu gió tây.

Sáng thứ Tư, mẩu giấy về chuyện ấy vẫn nằm trên bàn bếp. Bác giữ trạm lấy cuốn sổ gió xuống. Trong sổ có $120$ tuần, và mỗi ngày có một mũi tên chỉ hướng gió.

"Vậy mình làm như hôm qua," Alice nói. "Tin mới là thứ Hai. Mình gạch hết các tuần không khớp với tin ấy, rồi xem những thứ Sáu còn lại."

| | Thứ Sáu gió tây | Thứ Sáu gió khác | Tất cả |
|---|---:|---:|---:|
| Thứ Hai gió tây | 10 | 30 | 40 |
| Thứ Hai gió khác | 20 | 60 | 80 |
| **Tất cả** | **30** | **90** | **120** |

Hai bạn gạch đi $80$ tuần. Trong $40$ tuần còn lại, $10$ tuần có gió tây vào thứ Sáu, tức một phần tư. Còn khi chưa gạch gì thì là $30$ trên $120$. Cũng một phần tư. Alice đã bỏ đi hai phần ba cuốn sổ mà câu trả lời không hề nhúc nhích.

## Người dưng

Cứ bốn thứ Hai gió tây thì bà của bác nông dân đúng một lần, và chừng ấy lần đúng cũng đủ để người ta nhớ mãi. Nhưng thứ Hai chẳng báo cho bà điều gì. Hai biến cố gọi là **độc lập** nếu tin về biến cố này không làm thay đổi xác suất của biến cố kia. Chữ ấy nói về xác suất, và bao giờ cũng nói về hai biến cố trở lên, không bao giờ về một biến cố đứng một mình.

![Hình 1. Vẫn 120 tuần, xếp hai cách. Bên trái, tỉ lệ thứ Sáu có gió tây ở hai cột bằng nhau. Bên phải thì khác nhau.](figs/01-vi.svg)

Hỏi theo chiều ngược lại cũng thế. Trong $30$ tuần mà thứ Sáu có gió tây, $10$ tuần có gió tây từ thứ Hai, tức một phần ba, và trong cả cuốn sổ, thứ Hai cũng có tỉ lệ ấy, $40$ trên $120$. Mình là người dưng với người ta thì người ta cũng là người dưng với mình.

Có một cách thử nhanh. Một phần ba số tuần có gió tây vào thứ Hai. Một phần tư của *số đó* có gió tây vào thứ Sáu, đúng như trong mọi tuần. Vậy trọng lượng của "cả hai" là một phần ba của một phần tư:

$$\frac{10}{120}=\frac1{12}=\frac13\cdot\frac14$$

Với các biến cố độc lập, ta được nhân thẳng các xác suất với nhau. Nếu trọng lượng của "cả hai" đúng bằng tích ấy thì hai biến cố độc lập, còn nếu bằng số khác thì không.

Trong một cuốn sổ gió có thật, các con số hầu như chẳng bao giờ khớp đẹp như ở đây, kể cả khi hai ngày không dính dáng gì đến nhau. Vậy lệch một chút thì chưa chứng tỏ điều gì. Truyện 15.5 sẽ cho thấy một tỉ lệ có thể lệch đến đâu chỉ do ngẫu nhiên.

Thế còn hàng xóm thì sao? Thứ Năm và thứ Sáu chung nhau một đêm. Có $36$ thứ Năm có gió tây, và ở $24$ tuần trong số đó, đến thứ Sáu gió tây vẫn thổi. Sau một thứ Năm gió tây, xác suất cho thứ Sáu là $\frac{24}{36}=\frac23$. Sau một thứ Năm gió khác thì chỉ còn $\frac{6}{84}=\frac1{14}$. Vậy thứ Năm có mách cho ta đôi điều về thứ Sáu.

## Hai kẻ chẳng gặp nhau bao giờ

Oliver tìm được một cách dễ hơn để nhận ra người dưng. Nắng và mưa không bao giờ cùng có mặt trong sổ vào một buổi sáng, cậu bảo. Chúng chẳng gặp nhau bao giờ. Vậy chúng phải độc lập.

Hãy thử bằng một tin mới. Chữ của sáng nay là "nắng". Bây giờ xác suất để chữ ấy là "mưa" bằng bao nhiêu? Lúc nãy là $0{,}1$, và nó vừa rơi xuống $0$. Ảnh hưởng như thế là rất lớn. Hai biến cố xung khắc, tức là không thể cùng xảy ra, lại biết nhau quá rõ, giống như hai người luôn lo tránh ở chung một phòng. Phép nhân cũng nói vậy: $0{,}4\cdot0{,}1$ là $0{,}04$, còn "vừa ghi nắng vừa ghi mưa" thì nặng $0$.

![Hình 2. Tin "nắng" lấy hết phần của mưa. Hai biến cố xung khắc thì không độc lập.](figs/02-vi.svg)

## Lần tung thứ sáu

Có một chồng tách phải rửa. Oliver lấy một đồng xu xanh, đề nghị hễ ngửa thì cậu rửa. Đồng xu ngửa năm lần liền, và cậu rửa năm lượt. "Giờ thì phải sấp thôi," cậu nói, tay áo vẫn xắn cao.

Có phải thế không? Hãy lấy một đồng xu cân đối, mà mọi dãy sáu kết quả của nó đều nặng như nhau. Có $2^6=64$ dãy như thế. Tin mới là năm lần đầu đều ngửa. Viết N cho ngửa, S cho sấp, thì những dãy nào khớp với tin ấy?

$$\text{NNNNNN}\quad\text{và}\quad\text{NNNNNS}$$

Còn đúng hai dãy, và chúng nặng như nhau. Một dãy kết thúc bằng ngửa, một dãy kết thúc bằng sấp, nên xác suất là $\frac12$, y như ở lần tung đầu. Năm mặt ngửa đã gạch đi $62$ dãy, mà chẳng nói gì về lần thứ sáu.

![Hình 3. Sáu lần tung cho 64 dãy. Sau năm mặt ngửa còn lại hai dãy, mỗi dãy một kiểu kết thúc.](figs/03-vi.svg)

Điều ấy đã nằm sẵn trong mô hình từ đầu. Ai cho cả $64$ dãy cùng một trọng lượng là đã quyết định rằng đồng xu không nhớ gì, và quyết định ấy có lý, vì đồng xu làm gì có chỗ để cất ký ức. Nếu nó ngửa năm mươi lần liền, bạn nên nghi ngờ đồng xu thì hơn. Cũng có những thứ biết nhớ. Một chiếc túi đựng năm khuy đỏ và năm khuy xanh, bạn lấy ra năm chiếc mà không bỏ lại. Nếu cả năm đều đỏ thì chiếc thứ sáu là xanh, và ở đây câu "giờ thì phải xanh" lại đúng. Chiếc túi đã khác lúc đầu rồi.

::: {.verse}
**Đồng xu**

| Năm lần liền mặt ngửa,
| "Giờ phải sấp!" cậu reo.
| Đồng xu không có sổ,
| Đâu nhớ được mà theo.
|
| Không tai mà nghe kể,
| Không mắt ngó phía sau.
| Chỉ còn hai dãy khớp,
| Hai dãy nặng như nhau.
|
| Dãy này sấp ở cuối,
| Dãy kia thì ngửa ra.
| Chuyện cũ, xu chẳng biết,
| Kể cả tên mẹ cha.
:::

## Bác giữ trạm thấy gì dưới chiếc mũ

Oliver tung được mặt ngửa và rửa tách lượt thứ sáu. Alice bèn lấy đồng xu xanh của cậu, rút thêm một đồng xu đỏ trong túi mình, quay lưng lại, rồi tung cả hai lên bậu cửa sổ. Cô bé úp lên mỗi đồng một chiếc mũ. Bác giữ trạm đứng bên bếp lò, chỉ nhìn thấy hai chiếc mũ.

"Cháu mách bác một điều thôi," Alice nói. "Hai đồng cùng một mặt." Bác giữ trạm nhún vai, vì câu ấy chẳng cho bác biết gì về đồng xu đỏ. Rồi Alice nhấc chiếc mũ trên đồng xu xanh lên, và nó sấp. "Thế thì đồng đỏ cũng sấp," bác nói, mà chưa hề rời bếp lò một bước.

Không có phép thuật nào cả. Ở đây có ba điều để hỏi, và hai đồng xu của Alice có bốn trường hợp nặng như nhau:

| Đồng đỏ | Đồng xanh | Đỏ ngửa? | Xanh ngửa? | Cùng mặt? |
|---|---|---|---|---|
| ngửa | ngửa | có | có | có |
| ngửa | sấp | có | không | không |
| sấp | ngửa | không | có | không |
| sấp | sấp | không | không | có |

Mỗi điều có xác suất $\frac12$. Lấy hai điều bất kỳ thì trong bốn trường hợp có đúng một trường hợp mà cả hai cùng là "có". Vậy trọng lượng của "cả hai" là $\frac14$, đúng bằng $\frac12\cdot\frac12$. Hai điều nào cũng độc lập. Bây giờ lấy cả ba. Nếu cả ba là người dưng với nhau thì trọng lượng của "có cả ba" phải là $\frac12\cdot\frac12\cdot\frac12=\frac18$. Nhưng trường hợp đầu tiên có cả ba, mà nó nặng $\frac14$.

![Hình 4. Ba điều về hai đồng xu. Một điều riêng lẻ không nói gì về điều khác, còn hai điều gộp lại thì lộ điều thứ ba.](figs/04-vi.svg)

Vậy thử từng cặp là chưa đủ. Nhiều biến cố chỉ **độc lập với nhau** khi quy tắc nhân đúng cho mọi cách chọn hai biến cố trong đó, rồi ba, rồi nhiều hơn nữa. Dân điệp viên đã biết dùng mẹo này từ lâu. Hãy cho một người đưa tin mang đồng xu đỏ, người kia mang chữ "cùng" hoặc "khác". Ai bắt được một người thì chẳng biết gì về đồng xu xanh. Ai có cả hai thì biết.

## Bốn trạm và một cơn bão

Mà sao người ta lại thích người dưng đến thế? Vì gặp người dưng thì dễ tính toán. Đường dây điện báo từ trạm thời tiết ra biển đi qua bốn trạm nối tiếp nhau. Tin phải qua đủ cả bốn, nên đường dây chỉ chạy khi cả bốn trạm cùng chạy. Mỗi trạm có một máy, và cứ $100$ ngày thì máy chạy tốt $95$ ngày. Đó là con số ước lượng của bưu điện. Nếu các máy độc lập với nhau, ta được nhân các xác suất chạy tốt, và cũng được nhân các xác suất hỏng. Vậy cả bốn máy cùng chạy với xác suất

$$0{,}95^4\approx0{,}815$$

nghĩa là một đường dây kém, làm từ bốn cái máy tốt. Bây giờ đặt thêm vào mỗi trạm một máy thứ hai. Trạm chỉ im tiếng khi cả hai máy của nó cùng hỏng, với xác suất $0{,}05\cdot0{,}05=0{,}0025$. Vậy mỗi trạm chạy với xác suất $1-0{,}0025$, và cả đường dây với xác suất

$$(1-0{,}0025)^4=0{,}9975^4\approx0{,}990$$

![Hình 5. Bốn trạm nối tiếp nhau, lúc đầu mỗi trạm một máy, sau đó mỗi trạm hai máy.](figs/05-vi.svg)

Phép tính ấy dành cho những cái máy độc lập, mà cả tám cái đứng dưới cùng một bầu trời. Khi bão quật đổ cột dây, máy thứ hai hỏng theo máy thứ nhất, và tích kia chẳng nói lên điều gì. Vậy chỉ nhân khi bạn có lý do để tin rằng các bộ phận không hỏng cùng một lúc, và hãy nói lý do ấy ra thành lời.

## Con đường đã đi

![Hình 6. Khi nào một tin mới chẳng phải là tin.](figs/06-vi.svg)

Bác giữ trạm viết cho bác nông dân rằng bà của bác là người quan sát thứ Hai rất cẩn thận. Alice lật mẩu giấy lại, viết lên mặt sau:

::: {.verse}
**Khi tin chẳng phải là tin**

| Tin về, gạch sổ mấy trang,
| Phần còn, tỉ lệ vẫn ngang lúc đầu.
| Người dưng, hễ muốn gặp nhau,
| Nhân hai xác suất là mau ra liền.
| Nắng mưa tránh mặt, chớ nên
| Bảo là độc lập: nắng lên, mưa dừng.
| Ba tin, từng cặp người dưng,
| Mà hai đã rõ, xin đừng hỏi ba.
:::

Năm giờ chiều, mười ủy viên hội đồng thành phố leo lên đồi để than phiền về chuyện ô. Các ông đội mười chiếc mũ đen mua cùng một cửa hàng, và treo cả lên cái giá mũ cạnh cửa sổ. Các ông than phiền mãi đến khi trời tối. Rồi một cơn gió giật tung cửa sổ, thổi tắt đèn, và hất cả mười chiếc mũ xuống sàn. Nếu trong bóng tối mỗi ông nhặt lấy một chiếc, bao nhiêu chiếc mũ sẽ về nhà trên đúng cái đầu của chủ?

## Bí mật toán học

> $A$ và $B$ **độc lập** nếu $P(A\cap B)=P(A)\,P(B)$. Khi $P(B)>0$, điều này cũng có nghĩa là $P(A\mid B)=P(A)$.
>
> Các biến cố $A_1,\dots,A_n$ **độc lập** (với nhau) nếu với mọi cách chọn từ hai biến cố trở lên,
>
> $$P(A_{i_1}\cap\dots\cap A_{i_k})=P(A_{i_1})\cdots P(A_{i_k})$$
>
> Nếu điều này chỉ đúng với mọi cách chọn hai biến cố thì chúng **độc lập từng đôi một**. Đó là điều kiện yếu hơn.
>
> **Xung khắc không phải là độc lập:** nếu $A\cap B=\varnothing$ và cả hai có xác suất lớn hơn $0$ thì $P(A\cap B)=0\ne P(A)\,P(B)$.

Cách đọc các ký hiệu: $P(A\mid B)=P(A)$ nói rằng tin về $B$ để nguyên xác suất của $A$. Các số $i_1,\dots,i_k$ là số thứ tự của những biến cố được chọn. Nếu chọn biến cố thứ ba và thứ năm thì $i_1=3$, $i_2=5$, và quy tắc nói rằng $P(A_3\cap A_5)=P(A_3)\,P(A_5)$. Hai biến cố **xung khắc** là hai biến cố không bao giờ cùng xảy ra. Định nghĩa dùng phép nhân, vì như thế nó vẫn có nghĩa với biến cố có xác suất $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biến cố độc lập | Thứ Hai và thứ Sáu | Biết tin nào được phép quên |
| Quy tắc nhân | Một phần ba của một phần tư | Vừa để thử, vừa để tính |
| Biến cố xung khắc | Nắng và mưa | Lời nhắc: chúng không phải người dưng |
| Không có trí nhớ | Còn lại hai dãy | Khỏi ngồi đợi mặt sấp |
| Từng đôi, hay tất cả | Hai đồng xu dưới hai chiếc mũ | Chia một bí mật cho hai người đưa tin |
| Một nguyên nhân chung | Cơn bão trên bốn trạm | Hỏi xem cái gì có thể làm hỏng tất cả cùng lúc |

## Thử nghĩ xem

1. Gieo một con xúc xắc đỏ và một con xúc xắc xanh. "Tổng bằng $7$" có độc lập với "con đỏ ra $3$" không? Còn "tổng bằng $8$" thì sao?
2. Bác nông dân gieo một con xúc xắc bốn lần. Em trai bác bảo: "Một phần sáu, bốn lần, vậy xác suất có ít nhất một mặt sáu là bốn phần sáu." Nếu các lần gieo độc lập thì xác suất ấy là bao nhiêu?
3. Trong một căn bếp có hai chuông báo khói, và cứ mười đám cháy thì mỗi chuông im mất một. Người bán nói rằng cứ một trăm đám cháy mới có một lần cả hai cùng im. Muốn thế thì điều gì phải đúng? Hãy nêu một lý do khiến điều ấy có thể sai.

::: {.answers}
**Lời giải.** 1. Với tổng $7$, trong $36$ ô có một ô mà con đỏ ra $3$, và $\frac1{36}=\frac16\cdot\frac16$, nên hai biến cố này độc lập. Sau tin "tổng bằng $8$" thì còn năm ô, và con đỏ ra $3$ ở một ô. Đó là $\frac15$ chứ không phải $\frac16$, nên hai biến cố này không độc lập. (Con đỏ không thể ra $1$ được nữa, và các số khác chia nhau chỗ của nó.) 2. Xác suất không có mặt $6$ nào là $\left(\frac56\right)^4=\frac{625}{1296}$, vậy xác suất có ít nhất một mặt $6$ là $\frac{671}{1296}$, khoảng $0{,}518$. Người em đã tính những lượt có nhiều mặt $6$ hơn một lần. 3. Hai chuông phải hỏng độc lập với nhau. Điều ấy sai nếu hai chuông dùng pin từ cùng một hộp cũ, hoặc nếu cả hai treo ở chỗ khói không bay tới.
:::

## Ghi chú lịch sử

**Một phần mười hai triệu.** Trong một phiên tòa ở California vào thập niên 1960, công tố viên muốn chứng tỏ rằng một cặp nam nữ đã được nhận diện chắc chắn, không còn chỗ nghi ngờ. Ông gán một con số cho mỗi đặc điểm mà nhân chứng nhìn thấy: xe có phần màu vàng, một phần mười; đàn ông có ria mép, một phần tư; cô gái tóc đuôi ngựa, một phần mười; và ba đặc điểm nữa. Rồi ông nhân lại, được một phần $12$ triệu. Năm 1968, tòa án cao nhất của bang hủy bản án. Tòa viết rằng không có bằng chứng nào cho từng con số, cũng không có gì chứng tỏ các đặc điểm ấy độc lập. Chẳng hạn, đàn ông để râu cằm thường để cả ria mép.

*Nguồn: Tòa án Tối cao California, People v. Collins, 68 Cal.2d 319 (1968), văn bản trên trang của Trường Luật Stanford.*
