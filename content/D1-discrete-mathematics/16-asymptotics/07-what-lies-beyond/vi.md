---
title: Khó tìm, dễ kiểm
form: 2
quote: "Tìm bằng cách nào ư? Tôi có thời gian."
by: "Ông khách trên bến, tay cầm một tờ danh sách"
---

Trời chỉ còn đủ sáng để chèo hai mươi chặng, thêm một chặng nữa là tối. Vào buổi tối cuối cùng của mùa thu, bác hoa tiêu đi xem đèn trên cả hai mươi đảo vòng ngoài. Bác xuất phát từ đảo số 1, nơi có cảng, và cũng phải về lại đó. Hai mươi hòn đảo rồi về nhà mà chỉ có hai mươi chặng: muốn thế thì không được ghé đảo nào hai lần.

Ở Chương 10 đã có một câu hỏi kiểu này, và chẳng ai có quy tắc nào cho nó. Bốn giờ thuyền phải rời bến, mà bây giờ là giữa trưa.

![Hình 1. Hai mươi hòn đảo và ba mươi lối nước. Cảng nằm trên đảo số 1. Đảo nào cũng có ba lối.](figs/01-vi.svg)

"Nhiều lối thế này thì sai làm sao được," Oliver nói, rồi cầm lấy viên phấn.

## Viên phấn của Oliver

Cậu bắt đầu 1, 2, 8, 7, 16, 20, 15, 14, 5, 4, 12, 13, 19, 18, 17, 9, 10, 3. Rồi cậu dừng lại. Từ đảo 3 có lối đến 2, 4 và 10, mà cả ba nơi cậu đều đã qua. Đảo 6 và đảo 11 thì vẫn đang chờ, một đảo ở phía trên hải đồ, một đảo ở phía dưới.

![Hình 2. Lần thử đầu của Oliver. Sau 18 đảo thì hết lối đi tiếp.](figs/02-vi.svg)

Cậu lau bảng rồi thử lại: 1, 2, 3, 4, 5, 14, 13, 12, 11, 10, 9, 8, 7, 6, 15, 20, 19, 18, 17, 16. Đủ cả hai mươi đảo! Nhưng từ 16 không có lối về 1. "Bác ngủ lại đó một đêm cũng được," Oliver bảo. "Gần như vẫn là một vòng đẹp mà." Đến ba giờ, cậu đã lau bảng nhiều đến nỗi tấm hải đồ dưới lớp phấn bắt đầu nhạt màu.

## Ông khách có thời gian

Đúng lúc ấy có tiếng gõ cửa. Đó là ông khách hôm nào muốn biết thuyền 58 có trong sổ cảng hay không. Ông đã nghe chuyện những ngọn đèn, và ông chìa ra một tờ danh sách.

1, 2, 8, 9, 10, 3, 4, 12, 11, 18, 17, 16, 7, 6, 15, 20, 19, 13, 14, 5.

Alice hỏi ông đã tìm bằng cách nào.

"Tôi có thời gian," ông khách đáp.

Bạn không cần biết gì hơn, mà cũng chẳng cần tin ông ấy. Hãy đặt ngón tay lên Hình 1 và đi theo danh sách. Có hai điều phải kiểm tra. Có đủ mọi số từ 1 đến 20 không? Và bước nào cũng có lối đi không, kể cả bước cuối, từ 5 về 1?

| Danh sách | Đảo bị thiếu | Bước không có lối | Có thành vòng không? |
|---|---|---|---|
| lần đầu của Oliver | 6 và 11 | từ 3 đến 1 | không |
| lần hai của Oliver | không thiếu | từ 16 đến 1 | không |
| của ông khách | không thiếu | bước nào cũng có lối | có |

Hết thảy là hai mươi lần đánh dấu và hai mươi lần nhìn hải đồ. Ngay cả Oliver, mỗi giây nhìn một lần, cũng làm xong trong chưa đầy một phút. Với một trăm đảo thì là một trăm lần đánh dấu và một trăm lần nhìn. Số bước để kiểm tra lớn lên như $n$.

![Hình 3. Danh sách của ông khách trên hải đồ. Nó qua mỗi đảo một lần rồi khép lại.](figs/03-vi.svg)

::: {.verse}
**Tờ danh sách**

| Ông tìm lâu chóng, ai hay,
| Chỉ đưa ra một tờ này mà thôi.
| Ngón tay đi hết một hồi,
| Đủ hai mươi đảo, không rơi, không thừa.
| Còn khi chẳng có ai đưa,
| Thì do không có, hay chưa ai tìm?
:::

## Đi tìm thì tốn bao nhiêu

Vậy muốn *tìm* ra một danh sách như thế, và chắc chắn không bỏ sót, thì mất bao lâu? Có thể viết ra mọi thứ tự của mười chín đảo còn lại. Có $19!$ thứ tự, khoảng $1{,}2\cdot10^{17}$. Một chiếc máy mỗi giây kiểm tra được một tỉ danh sách cũng phải làm gần bốn năm.

Đi theo các lối như Oliver thì hơn. Từ cảng có 3 lối. Từ mỗi đảo về sau có nhiều nhất 2 lối, vì lối thứ ba là lối vừa đi tới. Sau 19 bước thì có nhiều nhất $3\cdot2^{18}=786\,432$ cách đi. Với chiếc máy, thế chẳng là gì, nên với hai mươi đảo thì chuyện đã xong: một chương trình tìm ra rằng có 30 vòng đi khác nhau.

Nhưng với những hải đồ khác, đảo nào cũng có ba lối, các lối có thể cắt nhau, mà nhiều đảo hơn thì sao? Cứ thêm một đảo là con số ấy gấp đôi.

| Số đảo | Số cách đi, nhiều nhất | Thời gian, nếu mỗi giây được một tỉ cách |
|---:|---:|---|
| 20 | $3\cdot2^{18}=786\,432$ | chưa đến một phần nghìn giây |
| 50 | $3\cdot2^{48}\approx8{,}4\cdot10^{14}$ | gần mười ngày |
| 100 | $3\cdot2^{98}\approx9{,}5\cdot10^{29}$ | 30 nghìn tỉ năm |

![Hình 4. Hải đồ từ 4 đến 10 đảo, mỗi đảo ba lối. Màu xanh: số bước để kiểm tra một danh sách. Màu cam: số cách đi phải thử, nhiều nhất.](figs/04-vi.svg)

Đó chính là chiếc thuyền Gấp Đôi trong cuộc đua ở truyện 16.3. Có những cách khôn khéo hơn, và với nhiều hải đồ thì chúng chạy nhanh. Nhưng phải nghĩ đến hải đồ xấu nhất, và ở đó chưa cách nào dám hứa là thoát được kiểu tăng của thuyền Gấp Đôi: cứ thêm một đảo, số bước vẫn có thể bị nhân với một số cố định lớn hơn 1.

Ta sẽ gọi một cách làm là **nhanh** nếu với hải đồ $n$ đảo nào nó cũng chỉ cần nhiều nhất $n^2$ bước, hay $n^3$, hay một lũy thừa cố định nào khác của $n$. Với một trăm đảo thì $n^3$ là một triệu bước, chiếc máy làm xong trước khi ta kịp chớp mắt. Cách làm nhanh cho vòng đi qua các đảo thì chưa ai tìm ra.

"Vậy là không thể làm được," Oliver nói.

Chỗ này phải cẩn thận. Ta chỉ biết là chưa ai tìm ra. Còn nói rằng không thể làm được tức là nói về mọi cách làm, kể cả những cách chưa ai nghĩ ra. Một điều như thế, liệu có bao giờ biết được không?

## Cái sàn dưới mọi cách làm

Có, đôi khi biết được, và ở đây ta trở lại với những tờ phiếu rơi xuống sàn ở truyện 16.4. Hồi ấy ta hỏi liệu có xếp được 1000 tờ phiếu với ít lần nhìn hơn sắp xếp trộn không. Hãy bắt đầu với ba tờ $a$, $b$, $c$.

Chúng có thể rơi theo $3!=6$ thứ tự. Mỗi lần nhìn là so hai tờ, và câu trả lời là một trong hai: tờ bên trái nhỏ hơn, hoặc không. Sau hai lần nhìn thì có nhiều nhất $2\cdot2=4$ dãy câu trả lời khác nhau. Nhưng có 6 thứ tự, nên phải có hai thứ tự nhận cùng một dãy câu trả lời. Khi ấy, dù là cách làm nào thì nó cũng xử lý hai thứ tự ấy y hệt nhau, và một trong hai sẽ ra kết quả sai. Hai lần nhìn là không đủ. Mà ta chẳng cần hỏi cách làm ấy hoạt động ra sao.

![Hình 5. Các câu hỏi cho ba tờ phiếu. Sáu thứ tự cần sáu chỗ kết thúc, mà hai lần nhìn thì có nhiều nhất bốn.](figs/05-vi.svg)

Cũng vậy, $h$ lần nhìn cho nhiều nhất $2^h$ dãy câu trả lời, còn $n$ tờ phiếu thì có $n!$ thứ tự. Vậy một cách làm chỉ dùng phép so, với một thứ tự nào đó của các tờ phiếu, phải cần ít nhất $h$ lần nhìn, với $h$ đủ lớn để $2^h\ge n!$.

| Số tờ | Số thứ tự | Không cách nào dưới | Sắp xếp trộn, nhiều nhất |
|---:|---:|---:|---:|
| 3 | 6 | 3 | 3 |
| 4 | 24 | 5 | 5 |
| 5 | 120 | 7 | 8 |
| 8 | 40 320 | 16 | 17 |
| 1000 | 1000! | 8530 | 8977 |

(Một chiếc máy đã nhân ra $1000!$. Số ấy nằm giữa $2^{8529}$ và $2^{8530}$.) Vậy cách làm tốt nhất mà người ta có thể tìm ra cũng chỉ bớt được nhiều nhất 447 trong 8977 lần nhìn. Đó là cái sàn dưới mọi cách làm, kể cả những cách của một nghìn năm tới. Nó đúng chừng nào các cách làm ấy chỉ dùng phép so. Nếu mỗi thuyền có sẵn một cái móc ghi số như ở truyện 16.2, thì cứ treo từng tờ lên, chẳng cần so gì cả.

## Chưa ai biết

Với vòng đi qua các đảo thì chưa có chứng minh nào như thế. Chưa ai có cách làm nhanh, mà cũng chưa ai chỉ ra được rằng không có cách nào nhanh.

Giáo sư Abel ra tiễn thuyền. "Giả sử một hải đồ không có vòng đi nào," ông nói. "Cháu sẽ đưa cho ông xem cái gì để ông tin?"

Alice nghĩ một lúc. Nếu có vòng đi, cô đưa ra danh sách. Nếu không có, cô có thể chỉ một hòn đảo chỉ có một lối. Nhưng một hải đồ có thể không có vòng đi dù chẳng có hòn đảo nào như thế. Với một số hải đồ thì có một lý do hay, còn với những hải đồ khác, cô sẽ phải thử hết mọi cách trong lúc ông đứng cạnh. Khi không có vòng đi, liệu bao giờ cũng tìm được một lý do dễ kiểm để đưa ra hay không, điều đó chưa ai biết.

Những câu hỏi kiểu này ở đâu cũng gặp. Bản đồ này tô được bằng ba màu không, như ở Chương 13? Ai bảo "có" thì đưa ra bản đã tô, và ta nhìn mỗi đường biên một lần. Những câu hỏi mà câu trả lời "có" kiểm tra nhanh được như vậy gọi chung là **NP**. Những câu hỏi có cách làm nhanh để trả lời thì gọi là **P**.

Có khi câu hỏi này đưa về được câu hỏi khác. Chẳng hạn Oliver chỉ đòi ít hơn: một đường đi qua mỗi đảo đúng một lần, bắt đầu và kết thúc ở đâu cũng được, như lần thử thứ hai của cậu. Hãy vẽ thêm một đảo số 21, có lối đến cả hai mươi đảo kia, rồi hỏi có vòng đi qua đủ 21 đảo không. Nếu có, bỏ đảo 21 ra thì phần còn lại là một đường đi cho Oliver. Ngược lại, nếu Oliver có một đường đi thì đảo 21 nối hai đầu của nó lại. Vậy cách làm nhanh cho vòng đi cũng là cách làm nhanh cho đường đi của Oliver.

Điều tiếp theo thì ta đành tin mà chưa chứng minh, vì chứng minh ấy chiếm mấy chương của một cuốn sách sau. *Mọi* câu hỏi thuộc NP đều đưa về được câu hỏi vòng đi, kể cả câu hỏi ba màu. Nếu có ai tìm ra cách làm nhanh cho vòng đi thì tất cả những câu kia cũng có. Còn nếu chỉ một câu trong số ấy không có cách làm nhanh thì vòng đi cũng không có.

"Vậy là tất cả nằm ở một câu hỏi," Alice nói. "Câu trả lời đã dễ kiểm thì có luôn tìm nhanh được không?"

Nói gọn lại: P và NP có là một không? Câu hỏi này đã để ngỏ hơn năm mươi năm nay. Phần lớn những người nghiên cứu nó tin rằng P và NP khác nhau, nhưng chưa ai có chứng minh.

## Trước khi tối

Bốn giờ, bác hoa tiêu đặt tờ danh sách lên ghế thuyền, chặn một hòn đá lên trên rồi chèo đi. Từ trên bến, mọi người thấy từng ngọn đèn một được xem qua. Đến đảo 14 thì trời nhá nhem, đến đảo 5 thì ngôi sao đầu tiên đã mọc trên các mái nhà, và khi con thuyền chạm vào bậc đá của đảo 1, người ta vẫn còn vừa đủ sáng để phân biệt mèo đen với mèo xám.

![Hình 6. Thuyền đã về.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ viên phấn đến câu hỏi còn để ngỏ.](figs/07-vi.svg)

::: {.verse}
**Về trước khi tối**

| Xếp phiếu: sàn đã thấy,
| Chẳng cách nào chui qua.
| Đi vòng: sàn chưa thấy,
| Lối nhanh cũng còn xa.
|
| Đèn cảng vừa thắp sáng,
| Con thuyền đã về nhà.
| Cách nhanh cho mọi vòng?
| Chưa một ai tìm ra.
:::

Thuyền đã về, chương này đã hết, và cuốn sách cũng hết theo. Nhưng vẫn còn dư một buổi tối. Còn những thứ để thử với dây buộc và giấy bút, còn mấy câu đố, và trang cuối cùng sẽ nhìn lại cả mười sáu chương.

## Bí mật toán học

> **Cái sàn của việc sắp xếp.** Mọi cách sắp xếp $n$ thứ khác nhau bằng cách so từng cặp đều cần, với một thứ tự nào đó, ít nhất
> $$\lceil\log_2n!\rceil$$
> lần so. Đó là $\Omega(n\log n)$, nên sắp xếp trộn là tốt nhất có thể, sai khác một hệ số.
>
> **Tìm nhanh và kiểm nhanh**, cho những câu hỏi có câu trả lời là có hoặc không, về một thứ có kích thước $n$:
>
> - Một câu hỏi thuộc **P** nếu có cách làm tìm ra câu trả lời trong $O(n^k)$ bước, với $k$ là một số cố định.
> - Một câu hỏi thuộc **NP** nếu mỗi câu trả lời "có" đều kèm được một **chứng cứ** (certificate), là thứ đưa ra xem được và kiểm tra được trong $O(n^k)$ bước.
>
> Câu hỏi nào thuộc P thì cũng thuộc NP. **P và NP có là một hay không, chưa ai biết.**
>
> Một câu hỏi thuộc NP là **NP-đầy đủ** nếu mọi câu hỏi thuộc NP đều đưa về được nó: có một cách làm nhanh đổi mỗi trường hợp của câu hỏi kia thành một trường hợp của câu hỏi này với cùng câu trả lời. Vì thế, nếu câu hỏi này có cách làm nhanh thì mọi câu hỏi thuộc NP đều có. "Đồ thị này có chu trình Hamilton không?" và "Đồ thị này tô được bằng ba màu không?" là những câu hỏi NP-đầy đủ.

Cách đọc các ký hiệu: $\Omega$ là cái sàn ở truyện 16.2, còn $\lceil\,\rceil$ nghĩa là làm tròn lên. Chu trình Hamilton là vòng đi trong truyện: nó qua mỗi đỉnh của đồ thị một lần rồi trở về. Hai chữ NP không có nghĩa là "không phải P". Chúng đến từ một cách mô tả cũ hơn, bằng một chiếc máy được phép đoán.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chứng cứ | Tờ danh sách của ông khách | Kiểm tra câu trả lời "có" mà không cần tin ai |
| P | Cách làm về nhà trước khi tối | Những câu hỏi có cách nhanh để trả lời |
| NP | Ngón tay trên hải đồ | Những câu hỏi mà câu trả lời "có" là dễ kiểm |
| Sàn dưới mọi cách làm | Sáu thứ tự, bốn dãy câu trả lời | Chứng minh rằng không thể nhanh hơn |
| NP-đầy đủ | Nhiều câu hỏi buộc chung một sợi thừng | Một cách làm nhanh là đủ cho tất cả |

## Thử nghĩ xem

1. Có người đưa danh sách 1, 6, 7, 16, 20, 19, 13, 12, 11, 18, 17, 9, 8, 2, 3, 4, 5, 14, 15, 6. Đó có phải là một vòng đi không?
2. Hai mươi lăm hòn đảo nằm thành năm hàng, mỗi hàng năm đảo, và chỉ có lối giữa hai đảo cạnh nhau trong một hàng hoặc một cột. Hãy chỉ ra thật nhanh rằng không có vòng đi nào.
3. Vì sao bốn lần nhìn không đủ để xếp bốn tờ phiếu, dù dùng cách nào?

::: {.answers}
**Lời giải.** 1. Không. Bước nào cũng có lối, kể cả từ 6 về 1, nhưng số 6 có hai lần trong danh sách, còn số 10 thì thiếu. 2. Tô các đảo màu đỏ và trắng như bàn cờ, bốn góc màu đỏ. Có 13 đảo đỏ và 12 đảo trắng, và lối nào cũng nối đỏ với trắng. Trên một vòng đi, đỏ và trắng xen kẽ nhau, nên số đảo hai màu phải bằng nhau. Lý do này cho câu trả lời "không" kiểm tra rất nhanh. Nhưng nó chỉ dùng được với những hải đồ tô được bằng hai màu mà số đảo hai màu không bằng nhau. 3. Bốn lần nhìn cho nhiều nhất $2^4=16$ dãy câu trả lời, mà có 24 thứ tự. Vậy có hai thứ tự nhận cùng những câu trả lời, và một trong hai ra kết quả sai.
:::

## Ghi chú lịch sử

**Một câu hỏi thay cho nhiều câu.** Năm 1971, Stephen Cook chỉ ra rằng có những câu hỏi thuộc NP mà mọi câu hỏi khác trong NP đều đưa về được. Một năm sau, Richard Karp chỉ ra điều ấy cho thêm 20 câu hỏi nữa, trong đó có vòng đi và việc tô màu đồ thị. Leonid Levin cũng có những kết quả tương tự vào khoảng thời gian ấy, độc lập với hai người kia. Về sau Karp kể rằng phần lớn các chứng minh đều dễ tìm, nhưng ông đã chịu thua ở vòng đi trong đồ thị vô hướng. Eugene Lawler và Robert Tarjan, mỗi người một mình, đã tìm ra chứng minh đó.

*Nguồn: S. Cook, The P versus NP Problem, Clay Mathematics Institute; R. M. Karp, lời giới thiệu cho bản in lại của Reducibility Among Combinatorial Problems, trong 50 Years of Integer Programming, Springer, 2010.*

**Một trăm chỗ ở.** Viện Toán học Clay giải thích bài toán có treo giải của mình như sau. Bốn trăm sinh viên muốn ở trong một ký túc xá có một trăm chỗ, và ông trưởng khoa có một danh sách các cặp không được cùng vào ở. Nếu ai đó đề nghị một trăm cái tên thì kiểm tra rất dễ. Nhưng số cách chọn một trăm người trong bốn trăm người còn nhiều hơn số nguyên tử trong vũ trụ mà ta biết, và chưa ai chứng minh được rằng không có cách nào hay hơn một cuộc tìm kiếm vô vọng.

*Nguồn: Clay Mathematics Institute, trang về bài toán P vs NP.*
