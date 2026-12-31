---
title: Ngã rẽ không có lối thứ ba
form: 2
quote: "Tôi lúc nào cũng hỏi loại thứ ba. Có thế người ta mới chịu cúi xuống gầm quầy mà tìm."
by: "Một khách quen của hàng dây thừng"
---

Ở chỗ đường chia đôi có một tấm biển hai cánh, một bên ghi CHẴN, một bên ghi LẺ, và Oliver đã mang theo ghế gập. Cậu quyết định ngồi đợi lối thứ ba. Người không biết $n$ chẵn hay lẻ, cậu nói, thì không đi đường chẵn được mà cũng không đi đường lẻ được, vậy phải có một lối dành cho người ấy. Con mèo ngồi xuống cạnh cậu, đúng chính giữa.

Chuyện là về đoạn cầu có $n$ hàng, mỗi hàng $n+1$ tấm ván. Ván đến theo từng bó hai tấm, và không được tháo bó nào ra. Vậy số $n(n+1)$ phải là số chẵn, mà mảnh giấy ghi $n$ thì gió đã thổi xuống sông.

Nếu $n$ chẵn thì Alice nhắm mắt cũng lát được. Nếu $n$ lẻ thì Oliver lát được. Nhưng đơn đặt hàng không nói là trường hợp nào.

::: {.verse}
**Lối thứ ba**

| Ngồi bên biển gỗ đợi chờ,
| Từ khi sáng sớm đến giờ chưa thôi.
| "Chẵn đây, lẻ đó, đủ rồi?
| Hẳn còn lối nữa cho tôi đi vòng."
|
| Bọ rùa rẽ trái thong dong,
| Mèo đen rẽ phải, mà lòng vẫn vui.
| Đến nơi, hai đứa cùng cười:
| Hai đường, một cửa, một người ngồi không.
:::

![Hình 1. Hai con đường tách nhau ở tấm biển, và cả hai cùng dẫn đến một cửa.](figs/01-vi.svg)

## Hai nửa cây cầu

Trước hết mọi người thử những đoạn cầu nhỏ, để biết có thể trông mong điều gì.

| Số hàng $n$ | Số ván $n(n+1)$ | Số bó |
|---:|---:|---:|
| 1 | 2 | 1 |
| 2 | 6 | 3 |
| 3 | 12 | 6 |
| 4 | 20 | 10 |
| 5 | 30 | 15 |
| 6 | 42 | 21 |

Chưa lần nào lẻ ra một tấm. Nhưng ở hẻm núi này không ai còn tin một cái bảng sáu hàng nữa. Alice kể cô sẽ lát ra sao, rồi Oliver kể cậu sẽ lát ra sao.

**Đường chẵn.** Giả sử $n$ chẵn, $n=2k$. Khi đó số hàng là số chẵn, và có thể đặt mỗi bó nằm vắt qua hai hàng. Viết bằng số: $n(n+1)=2k(2k+1)=2\cdot k(2k+1)$, và $k(2k+1)$ là số nguyên. Vậy $n(n+1)$ chẵn.

**Đường lẻ.** Giả sử $n$ lẻ, $n=2k+1$. Khi đó mỗi hàng có $n+1=2k+2$ tấm ván. Đó là số chẵn, nên có thể xếp các bó cho kín từng hàng một. Viết bằng số: $n(n+1)=(2k+1)(2k+2)=2\cdot(2k+1)(k+1)$. Vậy $n(n+1)$ chẵn.

![Hình 2. Bốn hàng, mỗi hàng năm tấm, và năm hàng, mỗi hàng sáu tấm. Bên trái các bó vắt qua hai hàng, bên phải các bó nằm gọn trong hàng.](figs/02-vi.svg)

Oliver chưa chịu. Alice đã dùng việc $n$ chẵn, mà có ai cho cô điều ấy đâu. Cậu đã dùng việc $n$ lẻ, điều ấy cũng chẳng ai cho cậu. Cậu nói rằng như thế thì chưa ai chứng minh được điều người ta đặt.

Nhưng gộp lại thì đã chứng minh được, nếu có thêm một điều nữa: *mỗi số nguyên đều chẵn hoặc lẻ, không có loại thứ ba.* Khi ấy, cầm một con số mà chẳng biết nó chẵn hay lẻ cũng không sao. Một trong hai con đường là của nó, và dù là đường nào thì cũng dẫn đến "$n(n+1)$ chẵn".

Cách này gọi là **chứng minh theo trường hợp**. Ta chia tất cả các khả năng thành vài loại, chứng minh điều cần có cho từng loại, và kiểm tra rằng các loại gộp lại không bỏ sót ai. Mỗi trường hợp cho thêm ta một điều đề bài không cho, một câu "giả sử" nho nhỏ, và nhờ thế mà đường dễ đi.

Câu nói rằng không có loại thứ ba đỡ cả ngã rẽ này. Câu ấy dễ tin, và hôm nay ta tạm tin nó. Lý do nằm ở Chương 8, nơi ta chia cho $2$ và xem số dư có thể là gì: $0$ hoặc $1$, ngoài ra không còn gì khác.

## Mười trường hợp, không có trường hợp mười một

Có một người đi qua, muốn bán một con số cho ai cần lát sân hình vuông: $4\,444\,447$ tấm lát. Đó có phải là số chính phương, tức là bình phương của một số nguyên, hay không? Có thể đi tìm căn bậc hai. Cũng có thể chỉ nhìn chữ số tận cùng.

Hãy viết một số tự nhiên bất kỳ thành phần chục và phần đơn vị, $n=10a+b$, trong đó $b$ là một trong mười chữ số. Định lý ở 3.1, với $10a$ thay vào chỗ của $a$, cho ta bình phương:

$$\begin{aligned}n^2&=100a^2+20ab+b^2\\&=10(10a^2+2ab)+b^2.\end{aligned}$$

Phần đầu là bội của $10$ nên tận cùng bằng $0$. Vậy chữ số tận cùng của $n^2$ là chữ số tận cùng của $b^2$, dù $a$ bằng bao nhiêu. Với $37$, đó là chữ số tận cùng của $49$, và đúng là $37^2=1369$. Còn $b$ thì chỉ có mười trường hợp.

| Chữ số tận cùng của $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| $b^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 |
| Chữ số tận cùng của $n^2$ | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

Không số chính phương nào tận cùng bằng $2$, $3$, $7$ hay $8$. Người kia lại mang con số của mình đi.

Đến đây Oliver phản đối, và phản đối có lý. Hôm đầu tiên người ta bảo ví dụ không đỡ được gì, thế mà giờ mười ví dụ lại đỡ được tất cả? Hôm đầu tiên danh sách dài vô tận, và bốn hàng chỉ là khúc đầu của nó. Ở đây danh sách có mười chỗ, *và không có chỗ thứ mười một*. Đã xem hết mọi trường hợp thì không còn là thử nữa. Đó là chứng minh.

![Hình 3. Từ chữ số tận cùng của một số đến chữ số tận cùng của bình phương số ấy. Các chữ số 6 đến 9 (màu cam) chỉ đến những chỗ đã có chữ số khác đến, và không có gì đến 2, 3, 7 và 8.](figs/03-vi.svg)

## Người không lên tiếng

Được đà, Oliver tự viết một chứng minh theo trường hợp của riêng mình.

> *Với mỗi số nguyên $n$, $n^2>0$.* Nếu $n$ dương thì $n\cdot n$ là số dương nhân số dương, nên dương. Nếu $n$ âm thì $n\cdot n$ là số âm nhân số âm, nên cũng dương. Cả hai con đường đều đến nơi. Vậy $n^2$ luôn luôn dương.

Trường hợp thứ nhất không có gì sai, trường hợp thứ hai cũng không. Vậy lỗi ở đâu?

Thiếu mất một trường hợp. Giữa các số âm và các số dương có số $0$ ngồi đó, mà chẳng ai mời. $0^2=0$, và số ấy không dương. Điều Oliver viết là sai, dù bên dưới có hai chứng minh đúng. Thêm trường hợp thứ ba vào thì được một điều đúng: $n^2$ không bao giờ âm, $n^2\ge0$.

![Hình 4. Hai con đường tốt, và ở giữa là một người không ai hỏi đến.](figs/04-vi.svg)

Vậy là chứng minh theo trường hợp có nhiều hơn một tấm ván so với những gì mắt thấy: tấm ván nói rằng "đã đủ hết". Bác Ponver xem tấm ấy trước tiên. Hai loại chồng lên nhau thì vài con số có tới hai đường để đi, chẳng sao cả. Có khe hở thì mới hỏng.

## Dùng vào việc gì?

Ta chia trường hợp khi mọi thứ rơi vào vài loại, và mỗi loại giúp ta theo cách riêng. Không nên chia khi các loại nhiều vô tận, hay khi loại nào cũng làm y một việc như nhau: lúc ấy một con đường là đủ cho tất cả.

Điều đã chứng minh được ở ngã rẽ thì ra đường thẳng dùng vẫn tốt. Người lát sân hình vuông quay lại, lần này với $2021$ tấm lát. Số này tận cùng bằng $1$, nên chữ số tận cùng không nói được gì. Nhưng với bình phương của số lẻ còn một cách thử thứ hai.

| Số lẻ $n$ | $n^2-1$ | Bằng mấy lần 8 |
|---:|---:|---:|
| 3 | 8 | 1 |
| 5 | 24 | 3 |
| 7 | 48 | 6 |
| 9 | 80 | 10 |

Lấy $n=7=2\cdot3+1$. Khi đó $7^2-1=48=4\cdot3\cdot4$, mà $3\cdot4$ chẵn, nên số ấy chia hết cho $8$. Cũng như thế, nếu $n=2k+1$ thì $n^2-1=4k^2+4k=4\cdot k(k+1)$. Số $k(k+1)$ là số ván của một đoạn cầu có $k$ hàng, mà đoạn cầu như thế thì luôn có số ván chẵn. Do đó $k(k+1)=2m$ với một số nguyên $m$ nào đó, và $n^2-1=4\cdot2m=8m$. *Bình phương một số lẻ luôn bằng một bội của $8$ cộng thêm $1$.*

Giờ đến $2021$: ở đây $2020=8\cdot252+4$ không phải là bội của $8$, nên $2021$ không phải là số chính phương. Trong chứng minh này không còn nhìn thấy ngã rẽ đâu nữa. Nó nằm bên trong, dưới tấm ván "$k(k+1)$ chẵn".

![Hình 5. Hình vuông 5 nhân 5 gồm bốn đoạn cầu 2 nhân 3 và thêm một tấm. Mỗi đoạn có ba bó, mỗi bó hai tấm, nên bốn đoạn có 4 · 3 · 2 = 8 · 3 tấm.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Định lý nằm trên cái gì. Bỏ tấm bên phải đi thì hai con đường chẳng đỡ được ai.](figs/06-vi.svg)

Bốn giờ chiều, Oliver gập ghế lại rồi đi vào một trong hai con đường. Cậu đến vừa kịp giờ ăn bánh. Tối hôm ấy trên tấm biển có mấy chữ viết bằng phấn:

::: {.verse}
**Không sót một ai**

| Chia ra thành từng loại,
| Đếm lại, chớ xem thường.
| Loại nào thì loại nấy
| Cũng phải có một đường.
|
| Còn ai chưa có lối?
| Kẻ ấy chẳng kêu ca,
| Đứng im như đi vắng:
| Là số không đấy mà.
:::

Sau nhà bác thợ làm bánh, cây cầu còn đi tiếp, và ở đó mọi người tìm thấy một kho báu: bốn mươi tấm ván đã lát sẵn, đánh số từ $0$ đến $39$. Có ai đó đã thử từng tấm, và cả bốn mươi tấm đều tốt. Trên tấm cuối cùng có dán một mảnh giấy, nói rằng những tấm sau đó cũng tốt, vì đến đây thì đã chắc rồi. Bác Ponver đọc mảnh giấy và đưa tay tìm bút chì. Cần bao nhiêu tấm ván tốt thì mới được tin tấm tiếp theo?

## Bí mật toán học

> **Chứng minh theo trường hợp.** Muốn chứng minh mệnh đề S, ta tìm hữu hạn trường hợp sao cho trong mọi tình huống có ít nhất một trường hợp xảy ra. Chứng minh S trong từng trường hợp. Khi đó S được chứng minh.
>
> **Định lý.** Với mỗi số nguyên $n$, số $n(n+1)$ chẵn.
>
> **Định lý.** Bình phương của một số nguyên không bao giờ tận cùng bằng $2$, $3$, $7$ hay $8$.

Cách đọc: nói theo lời của Chương 1 thì ta biết "A hoặc B", và biết "nếu A thì S" cùng với "nếu B thì S". Khi đó ta có S. Chữ "hoặc" cho phép cả hai, nên các trường hợp được phép chồng lên nhau. Khi đi qua hết từng thứ một của một danh sách hữu hạn, người ta còn gọi là **chứng minh vét cạn**, vì danh sách đã cạn. (Đôi khi người làm cũng cạn sức.)

Với chữ số tận cùng, ta đã lấy $n$ là số tự nhiên. Số âm có cùng bình phương với số dương tương ứng, ví dụ $(-7)^2=7^2$, nên định lý thứ hai đúng cho mọi số nguyên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chứng minh theo trường hợp | Hai con đường đến cùng một cửa | Khi mỗi loại giúp ta theo cách riêng |
| Các trường hợp đã đủ hết | Tấm biển không có cánh thứ ba | Tấm ván đỡ cả ngã rẽ |
| Chứng minh vét cạn | Mười chữ số, không có chữ số mười một | Khi chỉ có hữu hạn thứ |
| Trường hợp bị quên | Số $0$ lặng lẽ giữa hai con đường | Tìm một lỗi mà không câu nào để lộ ra |
| Hai số nguyên liên tiếp: $n(n+1)$ | Các hàng xếp kín bằng bó hai tấm | Biết rằng một tích là số chẵn |

## Thử nghĩ xem

1. Hãy chứng minh rằng $n^2+3n$ chẵn với mỗi số nguyên $n$. Bạn chia thành những trường hợp nào?
2. Có người chứng minh rằng mỗi số chính phương đều là bội của $3$, hoặc bằng một bội của $3$ cộng thêm $1$. "Nếu $n=3k$ thì $n^2=3\cdot3k^2$. Nếu $n=3k+1$ thì $n^2=3(3k^2+2k)+1$. Xong." Ai đã bị bỏ quên? Điều ấy có đúng không?
3. Số $1\,234\,568$ không phải là số chính phương. Vì sao? Còn chữ số tận cùng cho bạn biết gì về số $1\,234\,566$?

::: {.answers}
**Lời giải.** 1. Lấy $n$ chẵn và $n$ lẻ. Nếu $n$ chẵn thì $n^2$ và $3n$ đều chẵn. Nếu $n$ lẻ thì cả hai đều lẻ, mà hai số lẻ cộng lại được số chẵn. 2. Thiếu các số $3k+2$, ví dụ $5$. Điều ấy vẫn đúng: $(3k+2)^2=3(3k^2+4k+1)+1$. Một điều đúng vẫn có thể có một chứng minh bị thủng. 3. Số ấy tận cùng bằng $8$, mà không số chính phương nào như vậy. Số thứ hai tận cùng bằng $6$, có những số chính phương cũng thế, nên chữ số tận cùng không nói được gì. Thật ra nó cũng không phải là số chính phương, vì nó nằm giữa $1111^2=1\,234\,321$ và $1112^2=1\,236\,544$.
:::

## Ghi chú lịch sử

**Người đã tìm ra loại thứ ba.** Philolaus là người theo học thuyết của Pythagoras, viết sách vào khoảng năm 425 trước Công nguyên. Ông nói rằng số có hai loại riêng, lẻ và chẵn, cùng với một loại thứ ba, chẵn-lẻ, sinh ra khi trộn hai loại kia. Vậy Oliver không phải là người đầu tiên ngồi đợi lối thứ ba. Với các định nghĩa ở 3.2 thì không trộn được: không có số nguyên nào vừa chẵn vừa lẻ, như ta đã thấy ở 3.4. Còn việc không có số nguyên nào không chẵn cũng không lẻ thì ta vẫn đang tạm tin.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "Odd number", MacTutor, Đại học St Andrews.*

**Hàng chục triệu trường hợp.** Cần bao nhiêu lần xoay để giải khối Rubik, nếu nó bị xáo đến mức tệ nhất? Khối ấy có $43\,252\,003\,274\,489\,856\,000$ trạng thái. Bốn người đã chia chúng thành các tập và dùng tính đối xứng của khối, cho đến khi còn $55\,882\,296$ tập. Năm 2010, máy tính đã đi qua hết các tập ấy, với lượng tính toán mà một máy tốt thời đó phải làm trong $35$ năm. Trạng thái nào cũng giải được trong nhiều nhất $20$ lần xoay, và có những trạng thái cần đúng $20$ lần.

*Nguồn: Tomas Rokicki, Herbert Kociemba, Morley Davidson và John Dethridge, "God's Number is 20", cube20.org.*
