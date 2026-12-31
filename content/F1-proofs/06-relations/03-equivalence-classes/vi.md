---
title: Người anh em song sinh bị bỏ quên
form: 2
quote: "Sáng nào họ cũng chào tôi. Giá mà họ chào đúng tôi thì vui hơn."
by: "Người thợ bánh kia"
---

Chiều nào trên con ngõ mười hai nóc nhà cũng có mười ba ống khói bốc khói. Chẳng ai nhắc đến chuyện ấy. Người ta chỉ thấy những gì có trong danh sách của mình, mà ở thị trấn này danh sách nào cũng ghi mười hai nhà, mười hai người.

Sáng thứ Tư, ông thị trưởng vui lắm. Quy tắc "sinh cùng tháng" của người thợ đồng hồ hôm thứ Ba đã qua cả ba câu hỏi, nhưng nó có thể chia ra đến mười hai phường, mà trong tủ tòa thị chính chỉ có bốn lá cờ. Bây giờ ông có một quy tắc chia thành bốn phường. Nó có từ ngày có con ngõ, và trẻ con vẫn dùng nó để chơi:

*Hai người đi với nhau nếu từ cửa nhà người này đến được cửa nhà người kia bằng những bước dài bốn nhà.*

## Những bước dài bốn nhà

Cô bé Alice và cậu bé Oliver cùng giáo sư Abel đi thử dọc con ngõ. Bước tới cũng được, bước lùi cũng được, đứng yên một chỗ cũng được. Ở đây *đi đến* là đi bằng chân, còn *đi với* nghĩa là ở cùng một nhóm.

| Từ nhà | Đến nhà | Cách đi | Hiệu hai số nhà |
| --- | --- | --- | --- |
| 1 | 9 | hai bước tới | $8=4\cdot2$ |
| 9 | 5 | một bước lùi | $-4=4\cdot(-1)$ |
| 7 | 7 | đứng yên | $0=4\cdot0$ |
| 1 | 5 | một bước tới | $4=4\cdot1$ |
| 2 | 5 | không đến được | $3$ không phải bội của $4$ |

Rồi hai bạn đem ba câu hỏi hôm thứ Ba ra, và câu nào cũng trả lời được bằng chân. Mỗi người có đi với chính mình không? Có, cứ đứng yên là đã đến nơi. Có đúng cả hai chiều không? Có, đi được thì về được. Có bắc cầu không? Nếu có đường đi từ nhà $1$ đến nhà $9$, lại có đường đi từ nhà $9$ đến nhà $5$, thì nối hai đường lại, ta có đường đi từ nhà $1$ đến nhà $5$.

![Hình 1. Ba lần trả lời "có". Đứng yên, đi về, và hai chặng nối thành một.](figs/01-vi.svg)

Chân đã đi được thì tay cũng viết được. Người $a$ đi với người $b$ nếu hiệu $b-a$ bằng $4$ nhân với một số nguyên. Số nguyên ấy có thể là số $0$, cũng có thể là số âm. Với $a$ và $a$ thì hiệu là $4\cdot0$. Nếu $b-a=4k$ thì chiều về là $a-b=4\cdot(-k)$. Còn nếu $b-a=4k$ và $c-b=4m$ thì

$$c-a=(b-a)+(c-b)=4k+4m=4(k+m).$$

Điều này đúng với mọi số nguyên, kể cả số của những ngôi nhà chưa xây. Một quan hệ vừa phản xạ, vừa đối xứng, vừa bắc cầu gọi là **quan hệ tương đương**, và người ta hay viết nó bằng một dấu ngã, $a\sim b$. Riêng quan hệ này được dùng nhiều đến nỗi có tên riêng: $a$ và $b$ **đồng dư modulo** $4$. Thay số $4$ bằng số khác thì cũng làm được như vậy. Mặt đồng hồ dùng số $12$: ba giờ và mười lăm giờ nằm ở cùng một chỗ.

::: {.verse}
**Bước bốn nhà**

| Đứng yên gặp được một người,
| Hỏi ra mới biết: tôi rồi, còn ai?
| Sang nhà bác, bước khoan thai,
| Bước lùi từng ấy, về ngay cửa nhà.
| Bác đi sang được nhà bà,
| Nối hai chặng lại, thế là tôi sang.
:::

## Lớp của một người

Bây giờ hãy chọn một người và gom tất cả những ai đi với người ấy. Nhóm gom được gọi là **lớp tương đương** của người ấy, và lớp của người $a$ viết là $[a]$. Người thợ bánh ở nhà số $1$ gom được nhà số $5$, nhà số $9$, và cả chính mình, vì đứng yên thì cũng là đến được:

$$[1]=\{1;\ 5;\ 9\}.$$

Ông thị trưởng đã mua cho mỗi nhà trong mười hai nhà một cuốn sổ. Bìa cuốn đầu đề *Phường của số 1*, bìa cuốn sau đề *Phường của số 2*, và cứ như vậy cho đến số 12. Trong mỗi cuốn ông chép lớp của nhà ấy. Ông chép hết cả buổi tối thứ Ba. Đến trưa thứ Tư, giữa sảnh tòa thị chính đã có một hàng người đứng bực bội. Bà chăn ngỗng ở nhà số $11$ có tên trong phường của số $3$, trong phường của số $7$ và trong phường của chính bà, và cả ba phường đều đòi bà tiền may cờ.

Oliver muốn xem cho ra chuyện ngay. Nhưng Alice đang đứng bên cửa sổ đếm ống khói.

## Ngôi nhà đứng trước nhà số 1

"Có mười ba cái," cô nói.

Ở đầu dưới con ngõ, phía trước nhà số $1$, còn một ngôi nhà nữa. Nó không có số, vì ngày xưa thị trấn bắt đầu đánh số từ nhà bên cạnh. Trong nhà ấy có người anh em song sinh của người thợ bánh. Đêm ông nướng bánh, sáng ông đi giao, ai gặp cũng chào, và lần nào cũng chào bằng tên người anh em kia. Ông quen rồi. Không ai mời ông dự hội, và ông chưa từng có tên trong danh sách nào.

![Hình 2. Con ngõ buổi chiều và những bước dài bốn nhà. Mười ba ống khói bốc khói, mà chỉ mười hai nhà có số. Ngôi nhà ngoài cùng bên trái là nhà số 0.](figs/02-vi.svg)

Đứng ngay trước số $1$ là số $0$. Lúc đặt ra quy tắc chẳng ai nghĩ đến ông, vậy quy tắc có biết xếp ông vào đâu không? Có chứ. Từ nhà số $0$, một bước là đến nhà số $4$, hai bước đến nhà số $8$, ba bước đến nhà số $12$. Vậy ông đi với bác gác đêm, với ông chủ cối xay và với ông thị trưởng:

$$[0]=\{0;\ 4;\ 8;\ 12\}.$$

Ông thị trưởng viết cho ông cuốn sổ thứ mười ba. Và vì đi được thì về được, số $0$ cũng phải ghi thêm vào sổ của số $4$, số $8$ và số $12$.

Quy tắc có chỗ cho ông không phải nhờ may rủi. Nó đã trả lời "có" cho câu thứ nhất, nên phần tử *nào* cũng nằm trong lớp của chính mình. Không lớp nào rỗng, không ai bị bỏ lại, miễn là thị trấn chịu nhận rằng người ấy có sống ở đây.

## Hai cuốn sổ cùng đòi một người

Mực chưa khô thì đã có hai người đến đòi ông. Bác gác đêm cầm cuốn *Phường của số 4* đến, bảo trong sổ này có tên ông. Ông thị trưởng lấy cuốn *Phường của số 12* của mình ra, bảo tên ông ở trong sổ này cơ. Mỗi người nắm lấy một tay áo. Bác gác đêm nói một người không thể ở hai phường, ông thị trưởng cũng nói đúng như thế, và chỉ chút nữa là hai bên đánh nhau.

![Hình 3. Hai cuốn sổ cùng đòi người thợ bánh kia. Mở ra đặt cạnh nhau thì cả hai có đúng bốn cái tên như nhau.](figs/03-vi.svg)

Alice cầm cả hai cuốn, mở ra và đặt cạnh nhau. Cuốn này ghi $0$, $4$, $8$, $12$. Cuốn kia cũng ghi $0$, $4$, $8$, $12$. Đó là một phường mang hai cái tên.

Có phải tình cờ không? Cứ cho là một người $x$ nào đó vừa có tên trong sổ của $a$, vừa có tên trong sổ của $b$. Thế thì $x$ đi được đến $a$ và đến $b$. Quy tắc đúng cả hai chiều, nên $a$ cũng đi được đến $x$. Quy tắc lại bắc cầu, nên $a$ đi được đến $b$, qua ngả nhà $x$. Giờ lấy một người $y$ bất kỳ trong sổ của $a$. Người ấy đi được đến $a$, rồi từ đó đến $b$, nên cũng có tên trong sổ của $b$. Làm ngược lại cũng thế, ai có tên trong sổ của $b$ thì có tên trong sổ của $a$. Hai cuốn sổ là một.

![Hình 4. Lớp của a và lớp của b, vẽ như thể chúng khác nhau, có chung một người x. Nhưng khi ấy có đường đi từ a đến b, và ai ở lớp này cũng đến được lớp kia. Vậy hai đám mây thật ra là một.](figs/04-vi.svg)

Vậy hai lớp hoặc có đúng những người như nhau, hoặc không có chung một ai. Chuyện chung nhau một ít thì không có. Từ đó cũng biết khi nào hai cái tên chỉ cùng một lớp. Nếu $a$ đi với $b$ thì $a$ có tên trong sổ của $b$ và trong sổ của chính mình. Hai cuốn sổ có người chung, nên chúng là một. Ngược lại, nếu sổ của $a$ và sổ của $b$ là một thì $a$, vốn có tên trong sổ của mình, cũng có tên trong sổ của $b$, nên $a$ đi với $b$. Nói gọn: $[a]=[b]$ khi và chỉ khi $a\sim b$.

Không phải quan hệ nào cũng được như thế. Thử lấy quy tắc "cách nhau nhiều nhất một nhà", là quy tắc không bắc cầu. Quanh nhà số $1$ nó gom được $0$, $1$, $2$. Quanh nhà số $2$ nó gom được $1$, $2$, $3$. Hai nhóm này có người chung mà lại không bằng nhau.

![Hình 5. Bên trái là quy tắc bước bốn nhà: hai cuốn sổ có người chung thì là một. Bên phải là quy tắc cách nhau nhiều nhất một nhà: hai nhóm có người chung mà vẫn khác nhau.](figs/05-vi.svg)

Ông thị trưởng xếp những cuốn sổ giống nhau thành chồng.

| Trên bìa | Trong sổ |
| --- | --- |
| phường của 0, của 4, của 8, của 12 | 0; 4; 8; 12 |
| phường của 1, của 5, của 9 | 1; 5; 9 |
| phường của 2, của 6, của 10 | 2; 6; 10 |
| phường của 3, của 7, của 11 | 3; 7; 11 |

Mười ba cái tên, bốn phường. Người được lấy tên để gọi cả phường là một **phần tử đại diện**, và lấy ai trong phường cũng được. Bà chăn ngỗng đóng ba lần tiền thì được trả lại hai. Phân số cũng vậy: $\frac12$, $\frac24$ và $\frac36$ là ba cái tên của một số. Mua $\frac24$ cân đường thì được đúng bằng mua $\frac12$ cân, và trả cùng một số tiền.

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Tính chất thứ nhất lo cho không ai bị bỏ lại. Hai tính chất kia lo cho không hai phường nào chung người. Gộp lại: mỗi người ở trong đúng một phường.](figs/06-vi.svg)

::: {.verse}
**Hai cuốn sổ**

| Hai ông, hai sổ, một người,
| Mỗi ông nắm áo, đôi lời chưa xong.
| Đặt kề hai sổ mà trông,
| Từng dòng đều khớp, uổng công cãi rồi.
| Một phường, lắm cái tên thôi,
| Gọi tên nào cũng là người phường ta.
:::

Chiều hôm ấy, bác thợ sơn trèo lên tấm biển ở nhà ga, xóa số $12$ đi và viết lại: *13 người dân*. Người thợ bánh kia đứng dưới đọc đi đọc lại mấy lần. Ông hỏi có thể cho ông xin quy tắc cũ viết ra giấy được không, và ông thị trưởng chép cho ông vào một tờ giấy mỏng. Đó là bản duy nhất trong thị trấn, vì trẻ con thì đã thuộc lòng.

Bốn phường, mỗi người ở một phường, và một quy tắc trên tờ giấy. Nhỡ mất tờ giấy, trong tay chỉ còn bốn nhóm người thì sao? Từ bốn nhóm ấy có tìm lại được một quy tắc không?

## Bí mật toán học

> **Quan hệ tương đương.** Một quan hệ $\sim$ trên tập hợp $A$ vừa phản xạ, vừa đối xứng, vừa bắc cầu.
>
> **Lớp tương đương.** Với $a\in A$, lớp của $a$ là $[a]=\{x\in A : x\sim a\}$. Mỗi phần tử của một lớp là một phần tử đại diện của lớp ấy.
>
> **Không ai bị bỏ lại.** $a\in[a]$ với mỗi $a\in A$, nên không lớp nào rỗng. Điều này dùng tính phản xạ.
>
> **Hoặc là một, hoặc rời nhau.** $[a]=[b]$ khi và chỉ khi $a\sim b$. Nếu $[a]$ và $[b]$ có phần tử chung thì $[a]=[b]$. Điều này dùng tính đối xứng và tính bắc cầu.
>
> **Đồng dư.** Cho $n$ là số nguyên với $n\geq1$. Với các số nguyên, $a\equiv b\pmod n$ nghĩa là $n$ chia hết $b-a$. Đây là một quan hệ tương đương.

Đọc $a\sim b$ là "$a$ tương đương với $b$", $[a]$ là "lớp của $a$", và $a\equiv b\pmod n$ là "$a$ đồng dư với $b$ modulo $n$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Quan hệ tương đương | Đứng yên, đi về, nối hai chặng | Nói rằng hai thứ giống nhau về một mặt nào đó |
| Lớp $[a]$ | Cuốn sổ ngoài bìa một tên, trong ruột đủ mọi tên | Gộp nhiều thứ thành một |
| Không lớp nào rỗng | Người bị bỏ quên tìm thấy phường mình | Không sót ai |
| Hoặc là một, hoặc rời nhau | Bác gác đêm và ông thị trưởng cầm hai cuốn sổ giống hệt | Không ai ở hai phường |
| Phần tử đại diện | Một cái tên bất kỳ trên bìa | Để gọi tên một lớp |
| Đồng dư modulo $n$ | Những bước dài $n$ nhà | Tính với số dư, như trên mặt đồng hồ |

## Thử nghĩ xem

1. Con ngõ có thêm bốn nhà mới, từ số $13$ đến số $16$. Mỗi nhà vào phường nào? Có thêm phường thứ năm không?
2. Lấy một lớp học ở trường và quy tắc "sinh cùng tháng". Lớp tương đương của bạn gồm những ai? Có thể có ít hơn mười hai lớp tương đương không? Có lớp nào rỗng được không?
3. Viết phân số thành cặp, chẳng hạn $(1;\ 2)$ là $\frac12$. Hai cặp $(a,b)$ và $(c,d)$, với $b$ và $d$ khác $0$, tương đương với nhau nếu $a\cdot d=b\cdot c$. Trong các cặp $(1;\ 2)$, $(2;\ 4)$, $(2;\ 3)$, $(3;\ 6)$, $(4;\ 6)$, những cặp nào ở cùng một lớp?

::: {.answers}
**Lời giải.** 1. Số $13$ đi với $1$, số $14$ với $2$, số $15$ với $3$, số $16$ với $4$, vì lùi một bước bốn nhà là tới. Vẫn chỉ có bốn phường. Bốn nhà liền nhau bao giờ cũng thuộc bốn phường khác nhau. 2. Tất cả những bạn sinh cùng tháng với bạn, kể cả chính bạn. Có thể có ít hơn mười hai, nếu có tháng mà cả lớp học không ai sinh. Tháng ấy khi đó không có lớp tương đương nào cả. Lớp tương đương bao giờ cũng là lớp của một người nào đó, nên không bao giờ rỗng. 3. $(1;\ 2)$, $(2;\ 4)$ và $(3;\ 6)$ cùng một lớp, vì $1\cdot4=2\cdot2$ và $1\cdot6=2\cdot3$. Hai cặp $(2;\ 3)$ và $(4;\ 6)$ ở một lớp khác, vì $2\cdot6=3\cdot4$.
:::

## Ghi chú lịch sử

**Chữ "đồng dư".** Carl Friedrich Gauss đặt ý này ngay ở đầu cuốn sách về số nguyên của ông, in năm 1801. Năm 1808, một tờ tạp chí ở London thuật lại như sau: nếu số *a* chia hết hiệu của *b* và *c* thì *b* và *c* được gọi là đồng dư theo *a*, còn *a* gọi là modulus. Những bước dài bốn nhà trong con ngõ là trường hợp *a* bằng 4.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*

**Một nút thắt mang hai tên.** Hai nút thắt được coi là một nếu có thể gỡ dần nút này thành nút kia mà không phải cắt dây. Vào thế kỷ 19, Charles Little lập một bảng các nút thắt. Trong bảng có hai hình, mỗi hình mười chỗ dây bắt chéo, được ghi là hai nút khác nhau. Chúng là hai nút suốt khoảng 75 năm. Năm 1973, Kenneth Perko, nay là luật sư, nhận ra hai nút ấy là một. Ông kể rằng mình làm việc ấy bằng những hình vẽ trên một tập giấy vàng. Ngày nay chúng được gọi là cặp Perko: hai cái tên, một lớp tương đương.

*Nguồn: R. Elwes, "The revenge of the Perko pair", 2013, kèm bình luận của K. Perko.*
