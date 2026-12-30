---
title: Cuốn danh bạ chở bằng mười một cỗ xe
form: 2
quote: "Vô số trang thì cũng được thôi. Tôi chỉ xin các trang đến lần lượt, từng trang một."
by: "Bác thợ đóng sách, trên cỗ xe thứ chín"
---

Cuốn danh bạ mới của Topolia được chở đến bưu điện bằng mười một cỗ xe, mà đó mới chỉ là vần A.

Chính ông Edmund, trưởng bưu điện, đã đặt làm cuốn sách ấy. Ông có bộ ria mép dài, chiếc kính lúp bằng đồng và niềm say mê thứ tự ngăn nắp. Ông muốn mỗi khu phố mở của thành phố phải có riêng một trang. Ở Topolia, khu phố mở là khu mà ai ở trong đó cũng nhích được một chút về mọi phía mà chưa ra khỏi khu. Gộp hai khu mở lại, thường là có thêm khu thứ ba, và phần chung của hai khu mở cũng là khu mở. Bác thợ đóng sách đã làm ngày làm đêm, nhưng cứ xong một trang thì thành phố lại nghĩ ra thêm một trăm trang nữa.

Cô bé Alice, cậu bạn Oliver và giáo sư Abel chỉ định ghé vào mua một con tem. Đường đến quầy đã bị vần A chắn mất.

"Có vô số ngôi nhà," Oliver nói, "thì phải có vô số trang. Ông Edmund cần một bức tường dài hơn."

Bác thợ đóng sách ngồi phịch xuống cỗ xe thứ chín. Bác tuyên bố sẽ không đóng thêm trang nào, chừng nào chưa có ai nói cho bác biết một trang sách dùng để làm gì. Đó là câu hỏi hay nhất trong cả năm ở bưu điện, mà chẳng ai cảm ơn bác lấy một câu.

## Một trang dùng để làm gì

Ông Edmund rút một lá thư trong chồng thư ra làm ví dụ. Thư gửi đến một ngôi nhà, ta gọi là nhà $x$, và người gửi ghi thêm: *Xin chỉ đi trong khu $V$, vì phố bên có chó.* Vậy bác đưa thư phải tìm một trang có nhà $x$ mà không chỗ nào thò ra ngoài $V$. Cầm trang ấy trong tay, bác sẽ không gặp con chó. Còn bản thân khu $V$ thì chẳng cần có trong sách.

![Hình 1. Nhà x trong khu phố mở V, và một trang B có nhà x mà vẫn nằm gọn trong V. Trong mọi hình ở đây, khu phố mở có viền nét đứt.](figs/01-vi.svg)

Alice viết điều đó lên mặt sau của vần A. Sách đủ dùng nếu với mỗi nhà $x$ và mỗi khu phố mở $V$ quanh $x$, có một trang $B$ sao cho

$$x\in B\subseteq V.$$

Dấu $\in$ đọc là "ở trong", còn $\subseteq$ là "nằm gọn trong". Tất cả các khu phố mở gộp lại gọi là *tô pô* của thành phố, và một cuốn sách như vậy gọi là một **cơ sở** của tô pô. Khi đó mỗi khu phố mở là hợp của những trang nằm gọn trong nó, nên khu nào không có trang riêng cũng chẳng mất đi đâu.

Thế là câu hỏi đã đổi. Ta không hỏi thành phố có bao nhiêu khu phố nữa, mà hỏi ít nhất phải có bao nhiêu trang. Chắc là vô số. Nhưng "vô số" này không giống "vô số" kia. Một danh sách có thể dài mãi mà vẫn dùng được, miễn là trang nào cũng có số thứ tự. Bác đưa thư cứ lật lần lượt từng trang thì trang nào rồi cũng sẽ đến lượt. Những gì xếp được vào một danh sách như thế, dù hữu hạn hay vô hạn, gọi là **đếm được**. Các phân số thì xếp được: ở vòng thứ $n$, hãy ghi mọi phân số từ $-n$ đến $n$ có mẫu số không quá $n$. Vòng nào cũng hữu hạn, nên phân số nào rồi cũng đến lượt. Các số thực thì không. Bạn viết danh sách nào đi nữa, hãy ghép từ hai chữ số $1$ và $2$ một số thập phân khác số thứ nhất ở chữ số thứ nhất sau dấu phẩy, khác số thứ hai ở chữ số thứ hai, và cứ thế. Số này không có trong danh sách.

## Mỗi nhà một danh sách

Ở phố Dài, mỗi số thực có một ngôi nhà, và con số được sơn ngay trên cửa. Lấy nhà mang số $\sqrt2=1{,}41421\ldots$ rồi lập một danh sách cho riêng nhà này. Khu thứ $n$ trong danh sách chạy từ $\sqrt2-\frac1n$ đến $\sqrt2+\frac1n$, không kể hai đầu.

Bây giờ có lá thư kèm khu $V=(1{,}4;\ 1{,}42)$, tức là mọi nhà nằm giữa $1{,}4$ và $1{,}42$. Khu nào trong danh sách nằm gọn trong $V$?

| Khu thứ $n$ | Từ | Đến | Có nằm gọn trong $V$ không? |
|---:|---:|---:|---|
| 1 | 0,4142 | 2,4142 | không |
| 10 | 1,3142 | 1,5142 | không |
| 100 | 1,4042 | 1,4242 | không, bên phải còn thò ra |
| 173 | 1,4084 | 1,4200 | có, sát sạt |

![Hình 2. Những khu đầu tiên trong danh sách của nhà √2. Danh sách không bao giờ hết, và không có khu nào nhỏ nhất. Nhưng gặp khu V nào thì trong danh sách cũng có một khu đủ nhỏ.](figs/02-vi.svg)

Đổi sang khu $V$ khác cũng vậy thôi. Trong $V$, ngôi nhà còn một khoảng trống ở cả hai phía, và sẽ có lúc $\frac1n$ nhỏ hơn khoảng trống ấy. Không gian mà mỗi điểm đều có một danh sách đếm được như thế gọi là **thỏa tiên đề đếm được thứ nhất**. "Đếm được" ở đây không nói về số nhà, mà nói về danh sách khu của từng nhà: quanh một ngôi nhà có bao nhiêu khu phố cũng mặc, chỉ một danh sách là đủ thay cho tất cả.

## Bác đưa thư đi dạo

Danh sách ấy còn làm được nhiều hơn là tìm trang. Giả sử một số người đã nhận được thư màu vàng, còn bà Finch ở nhà $x$ thì chưa. Có điều, khu phố mở nào quanh bà, dù nhỏ đến đâu, cũng có người đã nhận. Gọi $A$ là tập hợp những người có thư vàng. Khi đó bà Finch thuộc **bao đóng** của $A$, viết là $\overline A$: khu phố mở nào quanh bà cũng có người của $A$ lọt vào.

Liệu bác đưa thư có thể ghé hết người này đến người khác trong $A$ để đến gần bà mãi không? Bác lấy danh sách của nhà bà. Khu nào thò ra ngoài khu trước thì bác chỉ giữ lại phần chung, và phần chung ấy cũng mở. Thế là bác có các khu $V_1\supseteq V_2\supseteq V_3\supseteq\cdots$, khu sau nằm gọn trong khu trước, và trong mỗi khu bác ghé thăm một người có thư vàng: $a_1$, rồi $a_2$, rồi $a_3$.

![Hình 3. Mỗi khu trong danh sách một lần ghé thăm. Từ lần thứ n trở đi, bác đưa thư không ra khỏi khu V thứ n nữa.](figs/03-vi.svg)

Bây giờ hãy chọn một khu phố mở bất kỳ quanh bà Finch, nhỏ tùy ý. Sẽ có một khu $V_n$ nằm gọn trong đó, và từ lần ghé thăm thứ $n$ trở đi, bác đưa thư ở luôn trong ấy. Ta nói dãy $a_1,a_2,a_3,\ldots$ **hội tụ** về $x$. Vậy trong không gian thỏa tiên đề đếm được thứ nhất, một điểm thuộc bao đóng của $A$ khi và chỉ khi có một dãy điểm của $A$ hội tụ về nó.

Oliver bảo tốn ngần ấy giấy chỉ để nói một điều ai cũng biết.

## Lá đơn từ Topolia Thượng

Giáo sư Abel hỏi có thư nào từ Topolia Thượng gửi xuống không. Ông Edmund tái mặt, bê ra một cái hộp. Bao nhiêu năm nay, ngày nào cô em họ của bà Finch ở Topolia Thượng cũng gửi xuống một lá đơn y hệt nhau: *Quanh nhà tôi có một khu phố mở mà chưa người đưa thư nào đặt chân tới.* Bác đưa thư thì thề rằng suốt thời gian ấy bác vẫn đang đi về phía nhà cô.

Topolia Thượng đông đến mức không danh sách nào ghi hết được dân, và có một luật lạ. Chỉ những khu thật lớn mới là khu mở: những người còn ở ngoài khu phải xếp được vào một danh sách. (Khu rỗng thì ở đâu cũng là khu mở.) Vì vậy khu phố mở nào quanh cô em họ cũng còn vô số người khác. Cô thuộc bao đóng của tập hợp tất cả những người khác.

Còn bác đưa thư? Bác ghé thăm $a_1,a_2,a_3$ và cứ thế, tức là một danh sách. Vậy khu "tất cả những ai không có tên trong danh sách của bác" là khu mở. Cô em họ ở trong khu ấy, và bác chưa đặt chân tới đó bao giờ.

![Hình 4. Ở Topolia Thượng, những người mà bác đưa thư ghé thăm xếp vừa một danh sách. Tất cả những người còn lại làm thành một khu phố mở, nên đường đi của bác không hội tụ về nhà cô em họ.](figs/04-vi.svg)

Lá đơn nói đúng, và nó vẫn đúng với mọi lộ trình mà bác có thể nghĩ ra để đi qua cửa nhà những người khác. Cô thuộc bao đóng của một tập hợp, vậy mà không dãy nào của tập hợp ấy hội tụ về cô. Suy ra nhà cô không thể có một danh sách đếm được, vì nếu có thì bác đưa thư đã tìm được đường.

## Một cuốn sách cho cả thành phố

Ông Edmund muốn biết chuyện mấy cỗ xe thì sao. Nếu ở phố Dài mỗi nhà một danh sách, thì vẫn là mỗi số thực một danh sách, và bác thợ đóng sách đã đội mũ định về.

Nhưng việc gì mỗi nhà phải có trang riêng? Alice nhìn lại $\sqrt2$ và $V=(1{,}4;\ 1{,}42)$. Giữa $1{,}4$ và $\sqrt2$ có một phân số, chẳng hạn $1{,}41$. Giữa $\sqrt2$ và $1{,}42$ cũng có, chẳng hạn $1{,}415$. Trang $(1{,}41;\ 1{,}415)$ có ngôi nhà và nằm gọn trong $V$. Nhà không ở chính giữa trang, mà nhà cũng chẳng phiền.

![Hình 5. Trang từ 1,41 đến 1,415 có hai đầu là phân số. Nhà √2 không ở chính giữa, nhưng có trên trang, và cả trang nằm gọn trong V.](figs/05-vi.svg)

Giữa hai số thực khác nhau bao giờ cũng có một phân số. Vậy chỉ cần những trang có hai đầu là phân số là đủ cho mọi nhà trên phố, và những trang ấy xếp được vào một danh sách. Hai đầu cứ lấy theo các vòng phân số lúc nãy. Vòng 1 có các đầu $-1,0,1$, được $3$ trang. Vòng 2 có chín đầu, từ $-2$ đến $2$, cách nhau một nửa, được $36$ trang. Vòng nào cũng hữu hạn, nên trang nào rồi cũng đến lượt. Không gian có một cơ sở đếm được gọi là **thỏa tiên đề đếm được thứ hai**. Những trang có mặt một ngôi nhà cũng chính là một danh sách cho nhà ấy, nên đã thỏa tiên đề thứ hai thì thỏa luôn tiên đề thứ nhất.

Bác thợ đóng sách lại bỏ mũ xuống. Bác không ngờ hôm nay mình còn được vui, và trong lúc tìm lọ hồ, bác ngâm nga:

::: {.verse}
**Bài ca của bác thợ đóng sách**

| Phố nào cũng có một trang,
| Hai trang ngủ cạnh, dậy hàng hai mươi.
| Ngày khâu, tối dán không ngơi,
| Râu tôi dính chặt vào nơi gáy vàng.
|
| Có người hỏi thật nhẹ nhàng:
| Một trang thì phải đảm đang việc gì?
| Ôm nhà, chừa chó, khó chi,
| Đánh cho con số, tức thì tôi khâu.
:::

## Hai món quà

Ai có một cuốn sách cho cả thành phố thì được tặng thêm hai món quà.

Món thứ nhất là một danh sách người đại diện. Mỗi trang không rỗng chọn lấy một cư dân. Khu phố mở nào không rỗng cũng chứa trọn một trang, nên cũng có một người đại diện. Một tập hợp có mặt ở mọi khu như thế gọi là **trù mật**, và không gian có một tập trù mật đếm được gọi là **khả ly**.

Món thứ hai là chuyện đèn đường. Giả sử thành phố đã mắc quá nhiều đèn. Mỗi ngọn chiếu sáng một khu phố mở, và tất cả cùng nhau chiếu sáng mọi ngôi nhà. Hãy lật cuốn sách: trang nào nằm trọn trong vùng sáng của một ngọn đèn nào đó thì giữ lại một ngọn như vậy. Bao nhiêu đèn còn lại tắt hết. Có nhà nào bị tối không? Không. Nhà nào trước đây cũng được một ngọn đèn chiếu tới, nên có mặt trên một trang nằm trọn trong vùng sáng ấy, và trang này đã giữ lại một ngọn đèn. Vậy một danh sách đèn đếm được là đủ. Không gian mà phủ mở nào cũng rút gọn được như thế gọi là không gian **Lindelöf**. Nếu lúc nào cũng chỉ cần giữ lại hữu hạn ngọn thì không gian gọi là compact. Đòi một danh sách thì khiêm tốn hơn.

![Hình 6. Phía dưới con phố là sáu trang sách, mỗi trang có một người đại diện. Phía trên là đèn. Mỗi trang giữ lại một ngọn đèn chiếu sáng trọn trang ấy, còn những ngọn màu xám thì được tắt.](figs/06-vi.svg)

"Thế thì bốn cái tên này chỉ là một thôi," Oliver nói.

## Năm giờ chiều

Đồng hồ trên mái điểm năm giờ. Bưu điện không giao thư vào một thời điểm, mà vào một khung giờ. Khung giờ $[a,b)$ bắt đầu ngay tại thời điểm $a$ và dừng lại ngay trước $b$. Ông Edmund lấy những khung giờ ấy, cùng mọi hợp của chúng, làm các tập mở của thời gian. Mỗi thời điểm $x$ có danh sách riêng, là các khung giờ $[x,x+\frac1n)$. Các thời điểm là phân số làm đại diện được, vì khung giờ nào cũng có một thời điểm như thế. Đèn thì cũng chỉ cần một danh sách, nhưng chứng minh điều đó thì một buổi tối không đủ, nên ta tạm tin.

Vậy có một cuốn sách cho mọi thời điểm không? Lấy thời điểm $x$ và khung giờ $V=[x,x+1)$. Trang ta cần phải có $x$, và không được có thời điểm nào sớm hơn $x$. Nghĩa là $x$ là thời điểm đầu tiên trên trang. Nhưng một trang có nhiều nhất một thời điểm đầu tiên.

![Hình 7. Khung giờ V bắt đầu tại x. Trang bắt đầu sớm hơn thì thò ra bên trái, trang bắt đầu muộn hơn thì mất x. Chỉ trang bắt đầu đúng tại x mới dùng được.](figs/07-vi.svg)

Thế là mỗi thời điểm cần một trang không dùng chung với thời điểm nào khác, và không danh sách nào chứa nổi ngần ấy trang. Alice lập một bảng cho các nơi. Xóm Ẩn Sĩ là nơi mới: dân ở đó đông hơn mọi danh sách, và ai cũng ở xa người khác đến mức riêng nhà mình đã là một khu phố mở.

| Nơi | Mỗi điểm một danh sách | Danh bạ chung | Danh sách đại diện | Danh sách đèn |
|---|---|---|---|---|
| Phố Dài | có | có | có | có |
| Các khung giờ | có | **không** | có | có |
| Xóm Ẩn Sĩ | có | không | không | không |
| Topolia Thượng | không | không | không | có |

Không có hai cột nào giống nhau, nên đây không phải bốn cái tên của cùng một thứ. Chỉ cột "Danh bạ chung" mới kéo được các cột kia theo: ở đó ghi "có" thì cả hàng đều "có". Ở nơi có thước đo, tức là các khu phố mở được sinh ra từ một khoảng cách, thì chỉ cần một chữ "có" ở một trong ba cột cuối là hai cột còn lại cũng "có". Chẳng hạn đã có đại diện thì các khu bán kính $1,\frac12,\frac13,\ldots$ quanh từng người đại diện làm thành một cuốn danh bạ chung. Các khung giờ có đại diện mà không có danh bạ chung, nên trên đời này không cây thước nào hợp với chúng.

## Con đường đã đi

![Hình 8. Một cuốn danh bạ chung cho ta mọi danh sách khác. Chỉ ở nơi có thước đo, hai trong số các mũi tên mới có đường về.](figs/08-vi.svg)

Đến tối, phố Dài đã có danh bạ. Cuốn sách có trang đầu, có trang thứ hai, không có trang cuối, và bức tường để đặt nó thì dài đúng như Oliver đã nói. Còn về các khung giờ, bác thợ đóng sách gửi lời từ chối, viết bằng thơ:

::: {.verse}
**Bác thợ đóng sách xin kiếu**

| Mỗi nhà một danh sách,
| Bác đưa thư tới ngay.
| Một cuốn cho cả phố,
| Nơi có, nơi khoanh tay.
|
| Phố nào có cuốn ấy
| Được tặng luôn hai phần:
| Một sổ người đại diện,
| Một sổ đèn thật cần.
|
| Khung giờ đèn cũng đủ,
| Đại diện đã họp rồi,
| Còn sách chung thì chịu:
| Mỗi lúc trang riêng thôi!
:::

Ông Edmund khóa cửa. Vừa khóa xong thì có tiếng gõ. Đó là bác đưa thư, cầm hai lá thư phải mang về từ phố Sương Mù. Một lá gửi ông Alfred, một lá gửi ông Wilfred. Bác bảo trong cả cuốn danh bạ mới, trang nào có ông Alfred thì cũng có ông Wilfred. Vậy lá nào đưa cho ai?

## Bí mật toán học

> Cho $X$ là một không gian tô pô.
>
> **Cơ sở:** một họ tập mở sao cho với mỗi tập mở $V$ và mỗi $x\in V$, có một tập $B$ trong họ thỏa $x\in B\subseteq V$.
>
> **Thỏa tiên đề đếm được thứ nhất:** mỗi điểm $x$ có một danh sách đếm được $V_1,V_2,\ldots$ các tập mở chứa $x$, sao cho mỗi tập mở chứa $x$ đều chứa trọn một tập trong danh sách. **Thỏa tiên đề đếm được thứ hai:** $X$ có một cơ sở đếm được.
>
> **Khả ly:** có một tập đếm được $D\subseteq X$ với $\overline D=X$. **Lindelöf:** mỗi phủ mở có một phủ con đếm được.
>
> **Định lý.** Nếu $X$ thỏa tiên đề đếm được thứ nhất và $A\subseteq X$, thì $x\in\overline A$ khi và chỉ khi có một dãy điểm của $A$ hội tụ về $x$.
>
> **Định lý.** Thỏa tiên đề đếm được thứ hai thì thỏa tiên đề thứ nhất, khả ly và Lindelöf. Nếu các tập mở của không gian sinh ra từ một khoảng cách, thì ba điều sau là một: thỏa tiên đề thứ hai, khả ly, Lindelöf.

Cách đọc các ký hiệu: $x\in V$ nghĩa là điểm $x$ thuộc tập $V$. $B\subseteq V$ nghĩa là mọi điểm của $B$ đều thuộc $V$. Dấu gạch ngang trên $\overline A$ chỉ bao đóng của $A$: tất cả những điểm $x$ mà mỗi tập mở chứa $x$ đều gặp $A$. Phủ mở là một họ tập mở gộp lại thì được cả $X$, còn phủ con là giữ lại một số tập trong họ mà vẫn phủ kín.

Trong định lý thứ nhất, một nửa là có sẵn. Nếu một dãy trong $A$ hội tụ về $x$ thì mỗi tập mở chứa $x$ đều có điểm của $A$, ở không gian nào cũng thế. Chỉ nửa còn lại mới cần đến danh sách, và Topolia Thượng cho thấy thiếu danh sách thì nửa ấy có thể sai.

## Sổ tay của Alice
| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ sở | Trang sách tránh được con chó | Mô tả mọi tập mở bằng một ít tập chọn sẵn |
| Đếm được thứ nhất | Danh sách của nhà √2 | Đi tới điểm của bao đóng bằng một dãy |
| Đếm được thứ hai | Một cuốn sách, trang nào cũng có số | Thay mọi tập mở bằng một danh sách |
| Khả ly | Mỗi trang một người đại diện | Cho một tập đếm được nói thay cả không gian |
| Lindelöf | Mỗi trang giữ lại một ngọn đèn | Rút một phủ mở thành một danh sách |
| Các khung giờ | Một trang chỉ có một thời điểm đầu tiên | Thấy hai tính chất cuối chưa cho ta cuốn sách |

## Thử nghĩ xem

1. Vì sao hai đầu của các trang ở phố Dài phải là phân số? Nếu ông Edmund cho dùng mọi số thực làm đầu thì sao?
2. Một thị trấn chỉ có hữu hạn người, còn các khu phố mở thì thế nào cũng được. Thị trấn ấy có thỏa tiên đề đếm được thứ hai không?
3. Với các khung giờ, dãy $\frac12,\frac13,\frac14,\ldots$ có hội tụ về $0$ không? Còn dãy $-\frac12,-\frac13,-\frac14,\ldots$ thì sao?

::: {.answers}
**Lời giải.** 1. Dùng mọi số thực làm đầu thì sách vẫn là một cơ sở, nhưng không xếp được vào một danh sách nữa. Các phân số đủ dày để chen vào giữa hai số thực bất kỳ, mà lại đủ ít để lập thành danh sách. 2. Có. Thị trấn hữu hạn thì chỉ có hữu hạn khu phố, nên cuốn danh bạ đầy đủ đã là một danh sách hữu hạn. 3. Dãy thứ nhất thì có: khung giờ nào bắt đầu tại $0$ cũng chứa mọi $\frac1n$ kể từ một $n$ nào đó. Dãy thứ hai thì không: khung giờ $[0,1)$ có $0$ mà không có lấy một thời điểm nào của dãy. Với các khung giờ, muốn tiến về một thời điểm thì phải đi từ những thời điểm muộn hơn.
:::

## Ghi chú lịch sử

**Rút một danh sách từ phủ bất kỳ.** Không gian của những ngọn đèn mang tên Ernst Lindelöf, người gắn bó gần cả đời với trường đại học ở Helsinki. Năm 1903, ông chứng minh rằng từ một họ tập mở bất kỳ trong không gian thông thường, luôn chọn được một phần đếm được mà vẫn phủ đúng ngần ấy chỗ. Ông còn nghiên cứu phương trình vi phân và hàm số của một số phức. Về sau ông thôi nghiên cứu để dạy học và viết sách giáo khoa. Ngày nay, mọi không gian mà phủ mở nào cũng rút được thành một danh sách đều mang tên ông. Cách chứng minh mỗi trang giữ một ngọn đèn dùng được ở bất cứ nơi nào có một cuốn sách đánh số.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ernst Leonard Lindelöf", MacTutor History of Mathematics; Encyclopedia of Mathematics, "Lindelöf space"; Math 3.0 Handbook, G1, ghi chú của chương 6.*

**Hai tiên đề về đếm.** Cách gọi "thứ nhất" và "thứ hai" bắt nguồn từ một cuốn sách năm 1914, cuốn *Grundzüge der Mengenlehre* của Felix Hausdorff. Ông dựng lý thuyết không gian tô pô từ vài quy tắc về lân cận, rồi đặt bên cạnh hai quy tắc về đếm: mỗi điểm một danh sách, và một danh sách cho cả không gian. Hausdorff khởi đầu bằng thiên văn học. Dưới bút danh Paul Mongré, ông còn in sách triết học, thơ và một vở kịch rất được khán giả hoan nghênh. Đến nay ta vẫn đếm hai quy tắc theo thứ tự của ông, dù cuốn sách cho cả thành phố bao giờ cũng chứa sẵn danh sách cho từng nhà.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Felix Hausdorff", MacTutor History of Mathematics; Math 3.0 Handbook, G1, ghi chú của chương 6.*
