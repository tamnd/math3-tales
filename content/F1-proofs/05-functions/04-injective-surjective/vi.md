---
title: Không móc nào chung, không móc nào trống
form: 2
quote: "Năm mươi năm rồi mà chưa ai đếm đến tôi."
by: "Người giữ áo già, nói về chiếc áo của mình"
---

Ông Loxenn có hai điều ước mà chỉ nói trong một hơi. "Không hai áo nào chung một móc, không móc nào thiếu áo," ông bảo vào sáng thứ Năm, rồi vặn thêm một cái móc vào cuối thanh treo ngắn và đi lau các con số. Chủ nhật này, sau năm mươi năm, ông sẽ nghỉ, nên những điều như thế phải có người chép lại.

Cô bé Alice chép thành hai dòng. Oliver cầm lấy bút chì, vẽ một dấu ngoặc nối hai dòng làm một. Cậu bảo đó chỉ là một điều ước, ông cụ nói hai lần thôi, người già hay thế. Áo nào cũng có móc riêng thì áo sẽ treo kín thanh, thế là xong.

Nghe cũng phải. Nhưng hai điều ước ấy có đúng là một không?

## Bốn buổi tối trên giấy

Muốn biết thì cứ thử với vài chiếc áo. Alice vẽ bốn buổi tối nho nhỏ. Trong mỗi buổi, mỗi chiếc áo có đúng một cái móc, nên buổi nào ta cũng có một hàm đi từ áo đến móc, như ở mục 5.1.

![Hình 1. Bốn buổi tối. Buổi đầu không móc nào chung, buổi thứ hai không móc nào trống, buổi thứ ba được cả hai, buổi thứ tư chẳng được điều nào.](figs/01-vi.svg)

| Buổi | Áo và móc | Có móc chung không? | Có móc trống không? |
|---|---|---|---|
| thứ nhất | 3 áo, 4 móc | không | có, móc 3 |
| thứ hai | 4 áo, 3 móc | có, móc 2 | không |
| thứ ba | 3 áo, 3 móc | không | không |
| thứ tư | 3 áo, 3 móc | có, móc 3 | có, móc 2 |

Cả bốn trường hợp đều xảy ra. Vậy đây là hai điều ước, và mỗi điều cần một cái tên. Một hàm được gọi là **đơn ánh** nếu không có móc chung, nghĩa là áo khác nhau thì móc khác nhau. Hàm được gọi là **toàn ánh** nếu không có móc trống, nghĩa là móc nào cũng có ít nhất một chiếc áo. Được cả hai thì gọi là **song ánh**, và khi ấy trên mỗi móc có đúng một chiếc áo.

Oliver tẩy dấu ngoặc đi. Lúc nãy trong đầu cậu chỉ có buổi tối thứ ba, vì buổi ấy ngăn nắp nhất.

## Làm sao biết chắc với 120 tấm vé

Có ba cái móc thì nhìn là xong. Với thanh treo dài, ta phải biết trước khi có người đến. Ở đó chiếc áo của vé $n$ treo ở móc $2n-1$: nhân đôi số vé rồi bớt một. Liệu có hai tấm vé nào về cùng một móc không?

Oliver thử các vé từ 1 đến 10 và được mười số lẻ khác nhau. Đó là dấu hiệu tốt, nhưng chưa nói được gì về vé 87. Cậu định so từng cặp vé khác nhau, mà 120 tấm vé thì có hơn bảy nghìn cặp.

Thế là Alice lật ngược câu lại. Hãy nghĩ đến hộ chiếu. Nơi cấp nói: "Hộ chiếu khác nhau thì số khác nhau." Người gác biên giới nói: "Trùng số thì là cùng một hộ chiếu." Chỉ có một điều làm câu thứ nhất sai, đó là hai hộ chiếu khác nhau mang chung một số, và cũng đúng điều ấy làm câu thứ hai sai. Vậy hai câu cùng đúng hoặc cùng sai. Với áo, ta được câu: "nếu cùng một móc thì cùng một áo". Câu này mở đầu bằng một đẳng thức, mà từ đẳng thức thì tính tiếp được. Ta lấy hai cái tên $a$ và $b$, chỉ những tấm vé cùng dẫn tới một cái móc. Khi đó

$$2a-1=2b-1,$$

suy ra $2a=2b$, suy ra $a=b$. Hai cái tên hóa ra là tên của cùng một tấm vé. Trong lập luận chẳng có gì nhắc đến 87 hay 120, nên mọi cặp vé đều được xét xong một lượt.

![Hình 2. Hai cái tên dẫn tới một cái móc. Chứng minh cho thấy cả hai đều là tên của cùng một tấm vé.](figs/02-vi.svg)

Bác bỏ thì dễ hơn nhiều. Chỉ một cặp áo chung móc là đủ.

Điều ước kia có cách chứng minh khác. Ai đó chỉ vào một cái móc, móc nào tùy ý, và ta phải nói được thứ gì đang treo ở đó. Nếu chỉ tính áo thì hỏng ngay ở móc 2, vì áo toàn treo ở móc lẻ. Một móc trống là đủ để bác bỏ. Nhưng hãy tính cả ô. Với móc lẻ $h$, câu trả lời là áo của vé $\frac{h+1}{2}$. Với móc chẵn $h$, đó là ô của vé $\frac h2$. Mỗi móc từ 1 đến 240 đều ứng với một tấm vé từ 1 đến 120, nên vào một tối mưa mà vé phát hết thì không móc nào trống.

## Chiếc áo thứ bảy

Sáu rưỡi tối, những vị khách đầu tiên đến. Họ có sáu người, mỗi người đưa cho Alice một chiếc áo. Cô treo áo lên thanh ngắn, thanh này từ sáng nay có bảy móc. Rồi cô đi tìm bút chì. Lúc quay lại, cô thấy Oliver đứng trước thanh treo, mặt mày hớn hở. Không móc nào chung. Không móc nào trống. Cả hai điều ước của ông cụ đã thành sự thật ngay từ trước khúc dạo đầu, mà chẳng ai phải vất vả gì.

Alice nhìn danh sách của mình. Sáu cái tên. Cô nhìn thanh treo. Bảy cái móc.

![Hình 3. Thanh treo ngắn tối thứ Năm. Sáu chiếc áo có vé, còn một chiếc thì không.](figs/03-vi.svg)

Nếu không có móc chung thì số móc ít nhất phải bằng số áo, vì mỗi chiếc áo chiếm riêng một móc. Nếu không có móc trống thì số áo ít nhất phải bằng số móc. Được cả hai thì hai số bằng nhau. "Bảy móc, vậy là bảy áo," Oliver nói chậm rãi, "mà khách có sáu. Thế là có một chiếc áo đến đây mà không có ai ở trong."

Hai bạn lần từng ống tay áo, và tìm ra chiếc áo chẳng ai mang đến. Áo màu đỏ sẫm, túi trái thủng một lỗ. Đó là áo của chính ông Loxenn. Ông vừa từ phòng trong bước ra, mắt nhìn xuống sàn. Mãi sau ông mới nói rằng thanh treo mà hở một móc thì trông như hàm răng sún. Cho nên suốt năm mươi năm, hễ chỉ còn đúng một móc trống là ông treo áo mình vào đó.

::: {.verse}
**Chiếc áo thứ bảy**

| Sáu người sáu áo đến đây,
| mà sao bảy móc treo đầy, bạn ơi?
| Áo thừa ai bỏ quên rồi?
| Thưa không, áo của chính người trông coi.
|
| Năm mươi năm chẳng nghỉ ngơi,
| giữ cho hàng móc nụ cười đủ răng.
:::

Điều ước thứ hai là của ông, và mỗi khi thiếu một chiếc áo, chính tay ông làm cho thành.

## Khi nào chỉ cần đếm, khi nào đếm không đủ

Phép đếm dùng được cả khi chưa treo chiếc áo nào. Nếu tám người đến một thanh treo có bảy móc thì thế nào cũng có người phải treo chung. Khéo tay mấy cũng không tránh được, và ta chưa biết đó sẽ là ai. Điều này được gọi là **nguyên lý ngăn kéo**, ở Việt Nam quen gọi là **nguyên lý Dirichlet**: đồ nhiều hơn ngăn thì có một ngăn chứa ít nhất hai món.

| Đồ vật | Ngăn | Điều chắc chắn |
|---|---|---|
| 8 chiếc áo | 7 cái móc | có hai áo chung một móc |
| 13 người | 12 tháng | có hai người sinh cùng tháng |
| 367 người | 366 ngày của năm dài nhất | có hai người trùng ngày sinh |

Khi số áo bằng số móc, chẳng hạn bảy và bảy, thì hai điều ước gắn với nhau. Nếu hai áo chung một móc thì chỉ còn năm áo cho sáu móc kia, nên ắt có một móc trống. Còn nếu có một móc trống thì bảy áo treo trên nhiều nhất là sáu móc, nên ắt có áo phải treo chung. Vậy hai điều ước hoặc cùng thành, hoặc cùng hỏng. Có lẽ Oliver đã nghĩ đến điều ấy. Nhưng cần tới hai điều kiện: hai số bằng nhau, và thanh treo có điểm cuối. Hãy tưởng tượng một thanh treo không có điểm cuối, với các móc 1, 2, 3 và cứ thế mãi, móc nào cũng có áo. Bây giờ mỗi chiếc áo dời sang phải một móc. Không có móc nào chung, vậy mà móc 1 lại trống.

![Hình 4. Thanh treo không có điểm cuối. Áo dời từ móc n sang móc n + 1, không móc nào chung, còn móc 1 thành trống.](figs/04-vi.svg)

## Một quy tắc, bốn câu trả lời

Quy tắc $x\mapsto x^2$ có phải là đơn ánh không? Người hỏi là giáo sư Abel. Tối ấy ông đến sớm và đứng thứ tư trong danh sách khách. Trả lời cho thật thà thì phải hỏi lại: đi từ đâu đến đâu?

![Hình 5. Bên trái: từ mọi số đến mọi số. Đường ngang ở độ cao 1 gặp đồ thị hai lần, đó là móc chung. Đường ngang ở độ cao −1 không gặp đồ thị, đó là móc trống. Bên phải: từ các số từ 0 trở lên đến các số từ 0 trở lên. Đường ngang nào cũng gặp đồ thị đúng một lần.](figs/05-vi.svg)

| Đi từ | Đến | Không móc nào chung? | Không móc nào trống? |
|---|---|---|---|
| mọi số thực | mọi số thực | sai: $-1$ và $1$ cùng về 1 | sai: không số nào về $-1$ |
| các số từ 0 trở lên | mọi số thực | đúng | sai: không số nào về $-1$ |
| mọi số thực | các số từ 0 trở lên | sai | đúng |
| các số từ 0 trở lên | các số từ 0 trở lên | đúng | đúng |

Từ 0 trở lên, số lớn hơn có bình phương lớn hơn, nên không hai số nào chung bình phương. Còn mỗi số $b$ từ 0 trở lên đều là bình phương của $\sqrt b$. (Căn bậc hai ấy lúc nào cũng có: đó là một tính chất của số thực mà ở đây ta chỉ mượn dùng.) Cả bốn lần quy tắc vẫn thế, vậy mà câu trả lời khác nhau. Vì vậy một hàm luôn mang theo tập xác định và tập đích của mình.

Hai quy tắc cũng có thể nối nhau như ở mục 5.3. Nếu khách khác nhau gửi áo khác nhau, và áo khác nhau treo móc khác nhau, thì khách khác nhau có móc khác nhau. Điều ước kia cũng vậy: nếu móc nào cũng có áo, và áo nào cũng có khách, thì móc nào cũng có khách.

Người bán vé tàu có đúng hai điều ước ấy. Điều thứ nhất thì phải hứa, vì chẳng ai muốn ngồi lên đùi người lạ. Điều thứ hai thì chỉ dám mong.

## Con đường đã đi

![Hình 6. Hai điều ước, cách chứng minh và cách bác bỏ từng điều.](figs/06-vi.svg)

::: {.verse}
**Hai điều ước**

| Hai tên về một móc chung,
| hóa ra một áo mang cùng hai tên.
| Móc nào bạn trỏ tay lên,
| tôi tìm được áo treo trên móc này.
|
| Móc chung, điều một bó tay,
| móc còn để trống, hỏng ngay điều nhì.
:::

Chiếc áo của ông Loxenn vẫn treo ở chỗ cũ, và Alice dành riêng cho chiếc áo một dòng trong danh sách. Sau bức tường, dàn nhạc bắt đầu chơi. Ba giờ nữa các cánh cửa sẽ mở, và khi đó sẽ chẳng ai đưa áo để xin số. Họ sẽ đưa số để xin áo. Liệu ta có đi được từ cái móc trở về với vị khách không?

## Bí mật toán học

Ký hiệu $a'$ đọc là "a phẩy". Đó chỉ là một cái tên thứ hai, và có thể rốt cuộc $a'$ chính là $a$. Hai gạch đứng trong $|A|$ chỉ số phần tử của $A$. Như ở mục 5.3, $g\circ f$ nghĩa là: $f$ trước, $g$ sau.

> **Đơn ánh.** Hàm $f:A\to B$ là đơn ánh nếu với mọi $a,a'\in A$: nếu $f(a)=f(a')$ thì $a=a'$. Để chứng minh, bắt đầu từ $f(a)=f(a')$ và đi tới $a=a'$. Để bác bỏ, đưa ra hai phần tử khác nhau có cùng giá trị.
>
> **Toàn ánh.** Hàm $f$ là toàn ánh nếu với mọi $b\in B$ tồn tại $a\in A$ sao cho $f(a)=b$. Để chứng minh, lấy $b$ tùy ý rồi chỉ ra một $a$ như thế. Để bác bỏ, đưa ra một $b$ không phải là giá trị của hàm.
>
> **Song ánh.** Hàm $f$ là song ánh nếu vừa là đơn ánh vừa là toàn ánh: với mỗi $b\in B$ có đúng một $a\in A$ sao cho $f(a)=b$.
>
> **Phép đếm.** Cho $A$ và $B$ hữu hạn. Nếu $f$ là đơn ánh thì $|A|\le|B|$. Nếu $f$ là toàn ánh thì $|A|\ge|B|$. Vì vậy, nếu $|A|>|B|$ thì không hàm nào từ $A$ đến $B$ là đơn ánh. Đó là nguyên lý ngăn kéo, tức nguyên lý Dirichlet.
>
> **Hai hàm nối nhau.** Cho $f:A\to B$ và $g:B\to C$. Nếu cả hai là đơn ánh thì $g\circ f$ cũng vậy: từ $g(f(a))=g(f(a'))$ suy ra $f(a)=f(a')$, rồi suy ra $a=a'$. Nếu cả hai là toàn ánh thì $g\circ f$ cũng vậy: với $c\in C$ có $b$ sao cho $g(b)=c$, và với $b$ ấy có $a$ sao cho $f(a)=b$.


## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đơn ánh | Không móc nào chung | Để biết một con số chỉ thuộc về một chiếc áo |
| "Cùng móc thì cùng áo" | Hai cái tên dẫn tới một móc | Để chứng minh bằng một đẳng thức |
| Toàn ánh | Không móc nào trống, không răng nào sún | Để biết chỗ nào cũng có thứ đi tới |
| Song ánh | Mỗi móc đúng một chiếc áo | Để ghép đôi các phần tử của hai tập hợp |
| Nguyên lý ngăn kéo | Tám chiếc áo và bảy cái móc | Để chắc chắn có một cặp mà không phải đi tìm |

## Thử nghĩ xem

1. Hãy chứng minh rằng $f(x)=3x+2$, từ tập số thực đến tập số thực, là song ánh.
2. Xét các số nguyên từ 0 trở lên, với quy tắc: số chẵn thì chia đôi, số lẻ thì bớt một rồi chia đôi. Chẳng hạn 4 và 5 đều về 2. Quy tắc này có phải là đơn ánh không? Có phải là toàn ánh không?
3. Năm ngón của một bàn tay đặt lên chiếc đàn xếp chỉ có bốn nút. Mỗi ngón chạm một nút. Điều gì chắc chắn, điều gì chưa chắc?

::: {.answers}
**Lời giải.** 1. Không có giá trị chung: từ $3x+2=3y+2$ suy ra $3x=3y$, rồi $x=y$. Không có giá trị nào bị bỏ sót: với số thực $b$, lấy $x=\frac{b-2}{3}$, ta được $3x+2=(b-2)+2=b$. 2. Không phải đơn ánh, vì 4 và 5 có cùng giá trị. Là toàn ánh, vì mỗi $m$ là giá trị tại $2m$. 3. Chắc chắn có hai ngón chạm cùng một nút. Chưa chắc là hai ngón nào, và cũng chưa chắc nút nào cũng có ngón chạm: cả năm ngón có thể dồn vào một nút.
:::

## Ghi chú lịch sử

**Ba từ trong một cuốn sách Pháp.** Các từ "injection", "surjection" và "bijection", tức đơn ánh, toàn ánh và song ánh, cùng xuất hiện ở trang 80 một cuốn sách về tập hợp in năm 1954. Tác giả là Nicolas Bourbaki, và đó là tên chung của cả một nhóm nhà toán học, phần đông là người Pháp. Trong tiếng Anh, người ta vẫn nói "one-to-one" và "onto". Năm 1959, nhà logic Robin Gandy viết trong một bài điểm sách rằng những khái niệm này rất cần có từ chuẩn, và hỏi liệu ba từ trong cuốn sách Pháp có được chấp nhận không. Chúng đã được chấp nhận, dù cách nói cũ vẫn còn. Nhưng "one-to-one" có một chỗ yếu: người thì hiểu là đơn ánh, người thì hiểu là song ánh. Các từ mới gọi tên từng điều ước một.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", các mục "injection" và "onto", MacTutor.*

**Ngăn kéo và chuồng bồ câu.** Ý tưởng "đồ nhiều hơn chỗ thì phải chen nhau" thường được gắn với Peter Gustav Lejeune Dirichlet và năm 1834, vì thế ta quen gọi là nguyên lý Dirichlet. Trong tiếng Đức, nguyên lý này có tên "Schubfachprinzip", nghĩa là nguyên lý ngăn kéo. Tên tiếng Anh dùng chữ "pigeonhole", vốn là lỗ chuồng bồ câu, và cũng là ô nhỏ để thư. Raphael Robinson đã dùng tên ấy trong một bài báo trình bày năm 1940, bên cạnh từ tiếng Đức. Nguyên lý nói rằng có một cặp mà không nói cặp nào, và chính nhờ thế mà hữu ích: ta có thể chắc chắn dù chưa hề đi tìm.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "pigeonhole principle", MacTutor.*
