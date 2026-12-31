---
title: Đoán một lũy thừa
form: 2
quote: "Xanh với cam thì có ý gì đâu. Nhà còn đúng hai thùng sơn dở, mà vợ tôi đã gọi về ăn cơm."
by: "Bác thợ sơn, khi được hỏi vì sao chọn hai màu ấy"
---

Sát vách Chi nhánh lát đường có một bác thợ sơn không bao giờ nỡ đổ sơn thừa đi. Tối hôm trước còn dở hai thùng, bác bèn trèo tường sang sân bên cạnh, sơn hết đống viên dài của ông thợ lát đường, một nửa màu xanh, một nửa màu cam. Bác làm giúp hàng xóm thôi, và chẳng nói với ai, vì bác vốn khiêm tốn.

Sáng ra thì công việc đã khác hẳn. Alice và Oliver đến để bàn chuyện những lối đi dài một trăm mét. Giờ trước mặt hai bạn là ba đống đá: viên ngắn vẫn màu xám, viên dài xanh và viên dài cam. Tòa Thị chính cấm hai lối đi giống hệt nhau, mà lối có viên xanh thì trông khác lối có viên cam.

Bác thợ sơn ngó qua tường. Nhờ có bác, bây giờ lát được bao nhiêu lối đi dài hai mươi mét khác nhau? Bác muốn viết con số ấy lên xe kéo của mình. Lá thư của Tòa Thị chính được chặn dưới một viên đá, để đó tính sau.

## Gần gấp đôi

Họ làm đúng như hôm trước đã học: nhấc viên cuối lên. Nếu là viên ngắn thì còn lại một lối ngắn hơn một mét. Nếu là viên dài thì còn lại một lối ngắn hơn hai mét, và có hai cách như thế, vì viên dài có thể xanh hoặc cam. Gọi $a_n$ là số lối đi có màu dài $n$ mét. Với mọi chiều dài từ ba mét trở lên,

$$a_n=a_{n-1}+2a_{n-2}.$$

Dài một mét thì có một lối. Dài hai mét thì có ba lối: hai viên ngắn, một viên xanh, hoặc một viên cam. Vậy $a_1=1$, $a_2=3$, và quy tắc cho số tiếp theo là $3+2\cdot1=5$.

![Hình 1. Tất cả các lối đi có màu dài một, hai và ba mét. Cổng ở bên trái.](figs/01-vi.svg)

Oliver trèo lên vài số: 1, 3, 5, 11, 21, 43. Cứ thế mà trèo đến hai mươi thì cũng được. Nhưng bác thợ sơn đã pha sẵn màu để viết lên xe, và biết đâu lần sau lại có người hỏi đến hai trăm. Lúc ấy Alice nhận ra một điều. Mỗi số gần gấp đôi số đứng trước. Có lần dư một, lần sau lại thiếu một, rồi lại dư một.

| Mét | Số lối | Hai lần số đứng trước | Chênh lệch |
|---:|---:|---:|---:|
| 2 | 3 | 2 | $+1$ |
| 3 | 5 | 6 | $-1$ |
| 4 | 11 | 10 | $+1$ |
| 5 | 21 | 22 | $-1$ |
| 6 | 43 | 42 | $+1$ |

## Chỗ nào cũng một câu hỏi

Dãy nào mỗi lần gấp đúng hai thì gồm các lũy thừa của 2: 2, 4, 8, 16, 32. Dãy ấy có theo đúng quy tắc của ông thợ không? Oliver thử ở mấy chỗ đầu tiên thử được.

$$8=4+2\cdot2,\qquad 16=8+2\cdot4,\qquad 32=16+2\cdot8$$

Đúng cả. Chỉ có phần đầu là sai, vì dãy bắt đầu bằng 2 và 4 chứ không phải 1 và 3. Cậu thử tiếp các lũy thừa của 3, tức là 3, 9, 27. Nhưng $9+2\cdot3$ bằng 15, không bằng 27. Vậy số 2 thì được, số 3 thì hỏng.

Thế có phải đem các lũy thừa của 2 ra thử ở mọi chỗ, thử đến tận cùng trời đất không? Hãy nhìn lại ba dòng trên. Chia dòng thứ nhất cho 2, dòng thứ hai cho 4, dòng thứ ba cho 8. Lần nào cũng còn lại đúng một dòng: $4=2+2$.

![Hình 2. Ba chỗ trong dãy các lũy thừa của 2. Chia xong thì chỗ nào cũng hỏi cùng một câu.](figs/02-vi.svg)

Đó là lý do người ta đoán một lũy thừa. Trong dãy các lũy thừa, muốn đi từ một số sang số kế tiếp thì lúc nào cũng nhân với cùng một số. Vì thế ba số mà quy tắc đem so với nhau luôn giữ nguyên tỉ lệ, dù ta nhìn vào chỗ nào. Lấy các lũy thừa của một số $r$ bất kỳ khác 0. Ở chỗ thứ $n$, quy tắc đòi $r^n=r^{n-1}+2r^{n-2}$. Chia cho $r^{n-2}$ thì $n$ biến mất:

$$r^2=r+2.$$

Phương trình này đúng thì các lũy thừa của $r$ theo đúng quy tắc ở mọi chỗ, còn sai thì chỗ nào cũng hỏng. Vô số câu hỏi đã gom lại thành một câu duy nhất. Viết lại thành $r^2-r-2=0$, tức là $(r-2)(r+1)=0$, mà một tích chỉ bằng 0 khi có một thừa số bằng 0. Vậy có đúng hai số dùng được. Một là 2, và số kia là $-1$.

Oliver cầm phấn gạch chéo số $-1$. Các lũy thừa của $-1$ là $-1,1,-1,1$. Theo dãy này, ai đặt lối đi dài một mét sẽ nhận được âm một lối. Người ấy sẽ phải mang một lối ở nhà đến rồi để lại sân.

::: {.verse}
**Âm một lối đi**

| Có bà đến hỏi mua hàng,
| Ông rằng: "Âm một, xin mang bù vào."
| Bà về vác lối qua rào,
| Đặt ngay cạnh cổng, ông chào thong dong.
| Bây giờ đếm lại cho thông:
| Trong sân số lối bằng 0, bà à.
:::

## Hai dãy cùng sai

Vậy là có một dãy theo đúng quy tắc nhưng mở đầu sai, và một dãy khác, đã bị gạch chéo, cũng theo đúng quy tắc nhưng chẳng có nghĩa gì. Giáo sư Abel nãy giờ vẫn ngồi trên đống viên ngắn. Ông hỏi: nếu cộng hai dãy ấy lại, chỗ nào vào chỗ nấy, thì được gì?

| Chỗ thứ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Lũy thừa của 2 | 2 | 4 | 8 | 16 |
| Lũy thừa của $-1$ | $-1$ | 1 | $-1$ | 1 |
| Tổng | 1 | 5 | 7 | 17 |

Oliver thử dãy tổng, và dãy ấy cũng theo đúng quy tắc: $5+2\cdot1=7$ và $7+2\cdot5=17$. Không thể khác được. Ở chỗ thứ 4, dãy thứ nhất nói $16=8+2\cdot4$, dãy thứ hai nói $1=-1+2\cdot1$. Cộng hai dòng ấy, vế trái với vế trái, vế phải với vế phải, ta được $17=7+2\cdot5$, đúng là dòng của dãy tổng. Ở chỗ khác cũng làm y như vậy. Còn nếu nhân cả một dãy với 5 hay với $\frac23$ thì hai vế của mỗi dòng cùng được nhân lên, nên dãy vẫn theo đúng quy tắc.

![Hình 3. Cộng hai dãy theo đúng quy tắc, chỗ nào vào chỗ nấy. Dãy tổng cũng theo đúng quy tắc.](figs/03-vi.svg)

Vậy muốn lấy bao nhiêu phần của dãy thứ nhất và bao nhiêu phần của dãy thứ hai cũng được. Gọi $b$ là số phần của các lũy thừa của 2, $c$ là số phần của các lũy thừa của $-1$. Dãy trộn là

$$b\cdot2^n+c\cdot(-1)^n,$$

và dù $b$, $c$ bằng bao nhiêu thì dãy trộn vẫn theo đúng quy tắc. Giờ đã sửa được phần đầu. Ở chỗ thứ 1 phải là số 1, ở chỗ thứ 2 phải là số 3:

$$\begin{aligned}2b-c&=1\\4b+c&=3\end{aligned}$$

Cộng hai dòng thì $c$ mất đi: $6b=4$. Vậy $b=\frac23$, suy ra $c=\frac13$. Oliver lấy tay áo lau dấu chéo trên số $-1$. Hóa ra họ cần đến số ấy, cần đúng một phần ba.

$$a_n=\tfrac23\cdot2^n+\tfrac13\cdot(-1)^n=\frac{2^{n+1}+(-1)^n}3$$

Nhưng mới chỉ sửa cho đúng hai số đầu. Ai bảo đảm các số sau cũng đúng? Chính quy tắc bảo đảm. Dãy các lối đi và dãy trộn có chung hai số đầu. Quy tắc làm ra số thứ ba từ hai số ấy, nên số thứ ba của hai dãy bằng nhau. Số thứ tư sinh ra từ số thứ hai và số thứ ba, nên cũng bằng nhau, và cứ thế, còn lát thêm được lối đi thì hai dãy còn bằng nhau.

![Hình 4. Dãy trộn với chiều dài từ một đến bốn mét. Lấy hai phần ba của lũy thừa của 2. Bớt đi một phần ba (đầu trắng) hoặc thêm một phần ba (đầu cam) thì vừa thành số nguyên.](figs/04-vi.svg)

Với hai mươi mét thì phải nhân hai mươi mốt số 2 với nhau. $2^{10}$ là 1024, nên $2^{20}=1024^2=1\,048\,576$ và $2^{21}=2\,097\,152$. Cộng 1, vì 20 là số chẵn, rồi chia cho 3. Được 699 051 lối đi khác nhau. Bác thợ sơn cần một chiếc xe dài hơn.

## Công thức nói gì

Giờ thì hiểu vì sao các số gần gấp đôi. Phần thứ nhất, $\frac23\cdot2^n$, mỗi lần gấp đúng hai. Phần thứ hai là một phần ba, lúc cộng lúc trừ, và không bao giờ lớn hơn thế. Vậy nghiệm nằm xa số 0 nhất quyết định dãy lớn nhanh đến đâu, trừ khi số phần của nghiệm ấy bằng 0. Còn nghiệm kia chỉ làm dãy chao qua chao lại. Số lối đi luôn là số nguyên gần $\frac23\cdot2^n$ nhất. Với mười mét, tích ấy là $682{,}67$, và có 683 lối.

![Hình 5. Số lối đi chia cho lũy thừa của 2. Các điểm chao quanh mức hai phần ba, và mỗi lần độ lệch giảm một nửa.](figs/05-vi.svg)

Giả sử bác thợ sơn để lại cho hàng xóm một cái sân có 2 lối dài một mét và 4 lối dài hai mét. Khi ấy $b=1$, $c=0$, và dãy chẳng chao chút nào.

Quy tắc hôm nay dễ tính ở hai điểm. Một là **tuyến tính**: chỉ lấy các số đứng trước, nhân với những số cố định, rồi cộng lại. Hai là **thuần nhất**: ngoài ra không cộng thêm gì nữa. Thiếu một trong hai điểm ấy thì hoặc dãy lũy thừa không theo được quy tắc, hoặc không trộn được hai dãy.

| Quy tắc | Thử $r^n$ thì sao | Dùng được mẹo này không? |
|---|---|---|
| $a_n=a_{n-1}+2a_{n-2}$ | Một câu hỏi, hai nghiệm | Được, với hai số phần |
| $a_n=2a_{n-1}+a_{n-2}-2a_{n-3}$ | Một câu hỏi, $r^3=2r^2+r-2$, có nghiệm 1, $-1$ và 2 | Được, với ba số phần |
| $a_n=a_{n-1}^2$ | Câu hỏi thay đổi theo $n$ | Không. Bình phương của 2 + 3 là 25, đâu phải 4 + 9 |
| $D_n=(n-1)(D_{n-1}+D_{n-2})$, thư lạc phong bì | Thừa số $n-1$ thay đổi theo $n$ | Không |
| $T_n=2T_{n-1}+1$, tòa tháp | Chia thì số 1 không co lại theo | Chưa dùng ngay được |

## Con đường đã đi

![Hình 6. Từ hai thùng sơn đến một công thức.](figs/06-vi.svg)

::: {.verse}
**Hai dãy số**

| Dãy này cứ gấp đôi lên,
| Mở đầu quá lớn, chẳng nên việc gì.
| Dãy kia âm một, lạ kỳ,
| Lại sang dương một, nghĩa gì nào đâu.
| Cộng hai dãy ấy với nhau
| Vẫn theo quy tắc, trước sau một lòng.
| Hai phần chọn khéo là xong,
| Số đầu đã trúng, cả dòng trúng theo.
:::

Ông thợ lát đường thích mẹo mới lắm, đem thử ngay với một quy tắc khác. Lát sau ông cầm tờ giấy quay lại. Ông đi tìm hai lũy thừa, và ông được 2 với 2. Hai lần đoán mà ra cùng một số thì làm thế nào?

## Bí mật toán học

> Hệ thức truy hồi $a_n=p\,a_{n-1}+q\,a_{n-2}$ với $p$, $q$ là những số cố định được gọi là **tuyến tính** và **thuần nhất**, và có **bậc 2**, vì nhìn lại hai số. Giả sử $q\neq0$. Các lũy thừa $r^n$ của một số $r\neq0$ theo đúng quy tắc khi và chỉ khi
>
> $$r^2=p\,r+q.$$
>
> Đa thức $x^2-p\,x-q$ là **đa thức đặc trưng**. Nếu đa thức có hai nghiệm khác nhau $r$ và $s$ thì mọi dãy theo đúng quy tắc đều là một dãy trộn
>
> $$a_n=b\,r^n+c\,s^n,$$
>
> và hai số đầu của dãy quyết định $b$ và $c$.
>
> Với bậc $k$ và $k$ nghiệm khác nhau thì cũng như vậy, có $k$ số phần và $k$ số đầu. Riêng câu cuối này ta tạm tin, chưa chứng minh.

Ký hiệu $r^n$ đọc là "$r$ mũ $n$". Với hai nghiệm thì lúc nào cũng tìm được $b$ và $c$, vì hai phương trình $rb+sc=a_1$ và $r^2b+s^2c=a_2$ có định thức $rs(s-r)$, và số này khác 0 khi hai nghiệm khác nhau và đều khác 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đoán một lũy thừa | Chỗ nào cũng một câu hỏi | Một phương trình thay cho vô số |
| Giữ lại nghiệm kỳ quặc | Số $-1$ từng bị gạch chéo | Một nghiệm thì chưa sửa được phần đầu |
| Trộn hai dãy | Hai dòng phép tính, cộng lại | Tạo dãy mới vẫn theo đúng quy tắc |
| Hai số phần | $\frac23$ và $\frac13$ | Để trúng hai số đầu |
| Nghiệm lớn quyết định | Gần gấp đôi, có chao một chút | Biết dãy lớn nhanh đến đâu |

## Thử nghĩ xem

1. Một dãy bắt đầu với $a_1=1$, $a_2=5$ và có quy tắc $a_n=5a_{n-1}-6a_{n-2}$. Hãy tìm công thức và thử lại ở chỗ thứ ba.
2. Hai dãy cùng theo quy tắc $a_n=a_{n-1}+2a_{n-2}$. Bạn chỉ biết chúng bằng nhau ở chỗ thứ 5 và chỗ thứ 6. Ở chỗ thứ 1 chúng có bằng nhau không?
3. Bắt đầu từ 1, 1 và dùng quy tắc $a_n=a_{n-1}-a_{n-2}$. Hãy viết ra mười số. Vì sao ở đây không có số thực $r$ nào dùng được?

::: {.answers}
**Lời giải.** 1. Phương trình là $r^2=5r-6$, tức là $(r-2)(r-3)=0$. Từ $2b+3c=1$ và $4b+9c=5$ ta được $c=1$, $b=-1$, nên $a_n=3^n-2^n$. Số thứ ba là $27-8=19$, còn quy tắc cho $5\cdot5-6\cdot1=19$. 2. Có. Quy tắc còn đọc ngược được: $a_{n-2}=\frac12(a_n-a_{n-1})$. Vậy chỗ 5 và chỗ 6 quyết định chỗ 4, rồi chỗ 3, chỗ 2, chỗ 1. 3. Dãy là $1,1,0,-1,-1,0,1,1,0,-1$, cứ sáu số lại quay vòng. Phương trình sẽ là $r^2-r+1=0$. Nhưng $r^2-r+1=(r-\frac12)^2+\frac34$ không bao giờ nhỏ hơn $\frac34$. Dùng số phức thì có hai nghiệm, và khi ấy mẹo này lại dùng được.
:::

## Ghi chú lịch sử

**Qua biên giới.** Các số 1, 3, 5, 11, 21, 43 mang tên Ernst Jacobsthal. Ông dạy ở Berlin, và năm 1934 chính quyền Hitler tước quyền dạy học của ông. Năm 1939 ông lên đường sang Anh ở với anh trai. Dọc đường ông ghé Trondheim thăm bạn, chiến tranh nổ ra, và ông ở lại. Năm 1942, ngay ở Na Uy ông cũng không còn an toàn. Một giáo sư từng bị giam lâu ngày trong trại nhắn ra: "Dù có phải bò sát đất mà qua biên giới thì họ cũng phải đi cho thoát." Trong số họ chẳng ai biết trượt tuyết. Họ chờ vài tuần trên vùng núi rồi vượt sang Thụy Điển.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ernst Jacobsthal", MacTutor History of Mathematics.*

**Vẫn dãy ấy trên sàn nhà.** Có một sàn nhà rộng hai mét và hai loại gạch: gạch đôi cỡ một mét nhân hai mét, gạch vuông cỡ hai mét nhân hai mét. Phần cuối sàn được lấp bằng một viên gạch đôi đặt ngang, hoặc hai viên gạch đôi đặt dọc, hoặc một viên gạch vuông. Vậy có một cách để đi thêm một mét và hai cách để đi thêm hai mét. Vì thế số cách lát những sàn dài 1, 2, 3 và 4 mét lại là 1, 3, 5 và 11.

*Nguồn: The On-Line Encyclopedia of Integer Sequences, A001045.*
