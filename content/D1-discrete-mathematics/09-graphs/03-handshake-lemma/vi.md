---
title: Những bậc lẻ đi thành đôi
form: 2
quote: "Chúng tôi không gửi con số nào sai. Chúng tôi gửi bảy số đúng, chỉ có một số hôm ấy không được khỏe."
by: "Thuyền trưởng tàu thư miền đông, trong bức thư thứ hai"
---

Trên bàn của bà giữ bản đồ có ba cái khay. Một khay để báo cáo đúng, một khay để báo cáo sai. Khay thứ ba đầy nhất, có dán mảnh giấy do chính tay bà viết: *Sai, nhưng sai ở đâu?*

Báo cáo là của các thuyền trưởng gửi về. Ngoài khơi có nhiều nhóm đảo, và thuyền trưởng nào đi ngang một nhóm thì ghi lại đã thấy ở mỗi đảo bao nhiêu cây cầu. Cầu dẫn đi đâu thì họ không ghi. Ở ngoài ấy, giữa hai đảo không bao giờ có quá một cây cầu. Các con số đến bằng bưu điện, còn bà giữ bản đồ phải nói xem chúng có thể đúng hay không. Bà đã già, lại hay say sóng. Thành ra báo cáo nào đáng ngờ đều nằm ở khay thứ ba, đợi có người ra tận nơi xem.

Sáng nay có bốn tờ mới. Oliver đã hỏi mượn thuyền. Alice cầm tờ báo cáo miền đông, đọc một lượt rồi đặt sang khay sai. "Tờ này đếm nhầm rồi," cô bé nói. Cô chưa từng đặt chân đến những đảo ấy. Làm sao cô biết?

| Báo cáo từ | Số cầu ở các đảo |
|---|---|
| Miền bắc | 3, 3, 2, 2, 2 |
| Miền đông | 4, 3, 3, 2, 2, 2, 1 |
| Miền nam | 3, 3, 1, 1 |
| Miền tây | 4, 4, 4, 1, 1 |

## Cái kéo

Cô giải thích trên một tấm bản đồ cả hai đã quen. Ở truyện 9.2 hai bạn đã vẽ năm hòn đảo ngoài cửa cảng, mỗi đảo một chấm, mỗi cầu một đường nối, vẽ kiểu gì cũng được. Các chấm là $a,b,c,d,e$, năm đường là $ab,ac,bc,cd$ và $de$. Bây giờ Alice lấy kéo cắt mỗi đường ở chính giữa.

![Hình 1. Năm đường bị cắt đôi ở giữa. Mỗi chấm giữ những nửa dính với nó, tất cả có mười nửa.](figs/01-vi.svg)

Mỗi nửa ở lại với cái chấm mà nó dính vào. Có bao nhiêu nửa? Đếm được bằng hai cách. Đếm theo chấm thì có $2,2,3,2$ và $1$, đúng là danh sách các bậc, vì bậc của một chấm là số đầu đường nối ở đó. Đếm theo đường thì có năm đường, mỗi đường cho hai nửa.

| Đếm theo chấm | Đếm theo đường |
|---|---|
| $2+2+3+2+1=10$ | $5\cdot2=10$ |

Vẫn là một đống nửa ấy, nên hai tổng bằng nhau, bất kể bản đồ trông thế nào. Nếu đồ thị có $m$ đường thì tất cả các bậc cộng lại là $2m$. Đó là **bổ đề bắt tay**. Bổ đề là một mệnh đề nhỏ đứng ra giúp những mệnh đề lớn hơn. Còn cái tên thì đến từ các bữa tiệc: mỗi cái bắt tay cần hai bàn tay, nên cộng số lần bắt tay của từng người khách, ta được gấp đôi số cái bắt tay.

Giờ hãy cộng báo cáo miền đông:

$$4+3+3+2+2+2+1=17$$

Tổng này phải bằng hai lần số cầu, mà $17$ không phải là hai lần một số nguyên nào. Vậy không ai cần ra tận nơi cũng biết có chỗ sai. Sai ở số nào thì tổng không nói.

::: {.verse}
**Cái kéo**

| Kéo đưa ngang một nhát,
| Đường nào cũng đứt đôi.
| Nửa nằm yên bên chấm,
| Không một mẩu nào rơi.
|
| Đếm theo chấm lần đầu,
| Rồi theo đường lần nữa.
| Vẫn bấy nhiêu cái nửa:
| Hai tổng phải bằng nhau.
:::

## Ai có bậc lẻ?

Hãy nhìn tổng ấy theo cách khác. Các số chẵn trong đó muốn bao nhiêu cũng được, cộng lại vẫn là số chẵn. Vậy các số lẻ cộng lại cũng phải ra số chẵn. Hai số lẻ cộng lại ra số chẵn. Ba số lẻ thì ngoài một đôi còn dư một số, nên tổng lẻ, và năm số hay bảy số cũng thế. Vậy phải có hai số lẻ, hoặc bốn, hoặc sáu, hoặc không có số nào. Trong mọi đồ thị, những chấm có bậc lẻ đi thành đôi.

![Hình 2. Ba tấm bản đồ. Chấm có bậc lẻ tô màu cam. Lần lượt có hai chấm, bốn chấm và không chấm nào.](figs/02-vi.svg)

Báo cáo miền đông có ba số lẻ là $3$, $3$ và $1$. Dùng quy tắc này thì chẳng cần cộng nữa. Trong khu phố cổ, cả bốn phần đều có bậc lẻ. Bốn là số chẵn, nên bổ đề không phản đối gì.

Bữa tiệc lại là chỗ tốt để thử. Hỏi mỗi người khách đã bắt tay mấy lần, rồi mời những ai trả lời bằng số lẻ xuống bếp. Người trong bếp luôn chia được thành từng đôi, dù họ có thích hay không. Nếu còn dư một người thì đã có ai quên mất một bàn tay.

## Mệnh lệnh viết bằng mực vàng

Vừa lúc ấy người đưa tin của hội đồng bước vào với một tờ giấy viết mực vàng. *Sắp nối một nhóm bảy hòn đảo mới. Mỗi đảo được đúng ba cây cầu. Thứ sáu cần có bản vẽ.* Nghe rất công bằng. Oliver vẽ xong sáu đảo có ba cầu, còn đảo thứ bảy mới có hai, cứ đứng đó chìa tay ra xin.

Nếu đồ thị có $n$ chấm và chấm nào cũng có bậc $k$ thì các bậc cộng lại là $n\cdot k$. Đó là hai lần số đường, vậy số đường là

$$m=\frac{n\cdot k}2$$

Với hội đồng thì được $21/2$, tức mười cây cầu rưỡi.

| Số đảo | Số cầu ở mỗi đảo | Tổng số cầu | Có bản đồ như vậy không? |
|---:|---:|---:|---|
| 7 | 3 | $21/2$ | Không |
| 7 | 4 | 14 | Có, xem Hình 3 |
| 8 | 3 | 12 | Có, xem Hình 3 |

![Hình 3. Hai bản vẽ cho hội đồng: bảy đảo, mỗi đảo bốn cầu, và tám đảo, mỗi đảo ba cầu.](figs/03-vi.svg)

Hội đồng chọn bản vẽ thứ hai, vì hòn đảo thứ tám là của bà dì ông thị trưởng. Từ quy tắc ấy cũng tính ra được số trung bình. Với $m$ đường và $n$ chấm, trung bình mỗi chấm có $2m/n$ đường, và với năm hòn đảo thì đó là $10/5=2$.

## Con dấu đóng hơi sớm

Còn ba báo cáo với các tổng $12$, $8$ và $14$. Tổng nào cũng chẵn. Oliver mừng lắm. Cậu lấy con dấu *Đúng*, đóng cả ba tờ rồi đem xuống bỏ vào thùng thư ở sảnh.

Alice nhìn bản chép báo cáo miền nam: $3,3,1,1$. Bốn hòn đảo, mà không bao giờ có hai cầu nằm cạnh nhau. Vậy đảo có $3$ cầu thì nối với mọi đảo khác. Có hai đảo như thế. Vậy mỗi đảo trong hai đảo còn lại nối với cả hai đảo ấy, tức là có ít nhất hai cầu. Nhưng báo cáo chỉ ghi một.

![Hình 4. Hai đảo có ba cầu. Khi ấy hai đảo kia có hai cầu, mà báo cáo ghi một.](figs/04-vi.svg)

Tổng thì chẵn mà bản đồ vẫn không có. Tổng lẻ nghĩa là "không". Tổng chẵn thì mới chỉ là "có lẽ". Oliver mất nửa tiếng bên thùng thư để câu mấy tờ báo cáo trở lên, bằng một cây thước và một mẩu kẹo cao su.

Nếu cho phép cầu trùng nhau và cả cầu quay về chính đảo của mình thì tổng chẵn là đủ. Cứ phát cho mỗi chấm đúng số nửa đường, rồi buộc các nửa lại hai cái một, gặp cái nào buộc cái ấy. Không nửa nào bị thừa, vì tổng số nửa là chẵn. Với đơn đồ thị thì phải vất vả thêm chút nữa.

## Số lớn nhất đi trước

Làm sao biết một danh sách có vẽ được thành bản đồ hay không? Alice đặt cho mỗi đảo miền bắc một tấm thẻ, ghi trên đó số cầu còn phải vẽ. Rồi cô làm việc khó nhất trước. Đảo có số lớn nhất được vẽ hết các đường của mình ngay, và các đường ấy đi tới những đảo có số lớn tiếp theo. Sau đó bỏ thẻ của nó đi, số của các đảo kia bớt một, rồi xếp lại các thẻ.

| Bước | Các thẻ | Làm gì |
|---:|---|---|
| 1 | 3, 3, 2, 2, 2 | Số 3 đầu tiên nối tới ba thẻ kế tiếp |
| 2 | 2, 2, 1, 1 | Còn 2, 1, 1, 2, xếp lại. Số 2 đầu tiên nối tới hai thẻ kế tiếp |
| 3 | 1, 1, 0 | Còn 1, 0, 1, xếp lại. Số 1 đầu tiên nối tới một thẻ |
| 4 | 0, 0 | Không còn gì phải vẽ. Bản đồ đã xong |

![Hình 5. Bản đồ miền bắc qua từng bước. Số trong chấm là số đường còn phải vẽ trước bước ấy. Đường mới tô màu cam. Hình bên phải đã vẽ xong.](figs/05-vi.svg)

Miền tây thì khác. Từ $4,4,4,1,1$, số $4$ đầu tiên nối tới mọi đảo khác, còn lại $3,3,0,0$. Giờ số $3$ cần ba đảo còn muốn có đường, mà chỉ có một. Vậy câu trả lời là không.

Nhưng có chắc là không? Biết đâu hòn đảo đầu tiên nên nối đi chỗ khác. Hãy thử với miền bắc. Bên trái Hình 6 là một bản đồ khác cũng mang các số $3,3,2,2,2$. Ở đó số $3$ thứ nhất, gọi là $v$, nối với ba đảo mang số $2$ mà không nối với số $3$ kia, gọi là $x$. Alice sẽ không mở đầu như thế. Bây giờ bỏ hai đường $vw$ và $xy$, rồi vẽ $vx$ và $wy$.

![Hình 6. Đổi hai đường vw và xy lấy vx và wy. Đảo nào cũng giữ nguyên số đường của mình.](figs/06-vi.svg)

Mỗi đảo trong bốn đảo mất một đường và được một đường. Mọi con số vẫn như cũ, mà $v$ nay đã nối với số $3$ kia, đúng ý Alice.

Lúc nào cũng làm được như vậy. Giả sử $v$ nối với $w$ mà không nối với $x$, trong khi số cầu của $x$ không kém $w$. Trong các cầu của $w$ có một cầu sang $v$, còn $x$ thì không có cầu nào sang đó. Vậy $x$ phải có một láng giềng $y$ không nối với $w$, và cũng không phải chính $w$. Thế là đổi được. Sau mỗi lần đổi, $v$ nối thêm được với một đảo mà Alice sẽ chọn. Số đường của $v$ chỉ có hạn, nên việc này có lúc xong. Vậy hễ có một bản đồ thì cũng có một bản đồ mở đầu theo cách của cô.

## Con đường đã đi

![Hình 7. Các con số đã nói gì về ba tờ báo cáo.](figs/07-vi.svg)

Cô ghi các lý do lên tờ báo cáo thứ tư, và bên dưới viết cho các thuyền trưởng mấy câu.

::: {.verse}
**Gửi các thuyền trưởng**

| Các ông thuyền trưởng đi xa,
|     Cộng danh sách trước, kẻo mà gửi sai.
| Tổng ra số lẻ, có ai
|     Đếm nhầm cầu ở đảo ngoài mất thôi.
|
| Tổng mà chẵn, chớ vội cười:
|     Số nào lớn nhất, xin mời nối ngay.
| Xếp rồi lại nối, luôn tay,
|     Đến khi mọi thẻ đều bày số không.
|
| Còn như thẻ lớn ngóng trông
|     Mà không đủ bạn, thì không nên hình.
:::

Bà giữ bản đồ đọc hai lần. Bà gỡ mảnh giấy trên khay thứ ba, lật mặt sau và dùng làm thẻ kẹp sách. Đến tối, bà xếp lại các bản đồ trong tuần. Có tấm mọi đảo nằm thành một chiếc vòng, có tấm mọi đảo đều níu vào một đảo ở giữa, mà cả hai tấm thì tuần trước bà đã gặp, tuần trước nữa cũng gặp. Bà không nhìn các con số của chúng nữa. Bà chào chúng. Những tấm bản đồ cứ quay lại hoài ấy là ai vậy?

## Bí mật toán học

> **Bổ đề bắt tay:** trong một đồ thị có $m$ cạnh, với $V$ là tập hợp hữu hạn các đỉnh, bậc của tất cả các đỉnh cộng lại bằng hai lần số cạnh:
>
> $$\sum_{v\in V}\deg(v)=2m$$
>
> Điều này vẫn đúng khi có nhiều cạnh giữa hai đỉnh và khi có khuyên, vì khuyên có hai đầu ở đỉnh của nó.
>
> **Đỉnh bậc lẻ:** số đỉnh có bậc lẻ là một số chẵn.
>
> **Đồ thị đều:** đồ thị $k$-đều có $n$ đỉnh thì có $nk/2$ cạnh. Vì vậy $nk$ là số chẵn.
>
> **Danh sách nào vẽ được thành bản đồ (Havel và Hakimi):** lấy một danh sách các số nguyên, không số nào nhỏ hơn $0$, xếp từ lớn đến nhỏ, và gọi số đầu là $k$. Gạch số đầu đi rồi bớt $1$ ở mỗi số trong $k$ số kế tiếp. Danh sách ban đầu là dãy bậc của một đơn đồ thị khi và chỉ khi danh sách mới cũng vậy. Nếu sau số đầu có ít hơn $k$ số, hoặc nếu có số tụt xuống dưới $0$, thì không có đồ thị nào như thế.

Ký hiệu $\sum_{v\in V}$ nghĩa là: cho $v$ đi qua mọi đỉnh và cộng những gì đứng phía sau. Ở phần cuối, ta xếp lại danh sách mới rồi làm y như vậy lần nữa. Mỗi lần danh sách ngắn đi một số, nên công việc có lúc kết thúc.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Các bậc cộng lại bằng $2m$ | Đường nối bị cắt đôi | Kiểm tra báo cáo mà không cần thuyền |
| Chấm bậc lẻ đi thành đôi | Những người khách trong bếp | Nhìn là thấy lỗi |
| $nk/2$ đường | Mười cây cầu rưỡi | Từ chối một mệnh lệnh không ai làm nổi |
| Tổng chẵn chưa đủ | Con dấu trong thùng thư | Phân biệt "không" với "có lẽ" |
| Số lớn nhất đi trước | Những tấm thẻ được xếp lại | Quyết định về một danh sách và vẽ luôn bản đồ |
| Đổi hai đường | $vw,xy$ thành $vx,wy$ | Sửa bản đồ mà giữ nguyên các con số |

## Thử nghĩ xem

1. Một đồ thị có $12$ đường, và mỗi chấm có bậc ít nhất là $3$. Đồ thị ấy có nhiều nhất bao nhiêu chấm?
2. Chín người trong một câu lạc bộ chơi theo từng đôi. Cuối buổi, mỗi người nói mình đã chơi cùng bao nhiêu bạn khác nhau. Có thể có năm người trả lời $3$ và bốn người trả lời $2$ không?
3. Có đơn đồ thị nào mang danh sách $4,3,3,2,2$ không?

::: {.answers}
**Lời giải.** 1. Tám. Các bậc cộng lại là $24$, mà mỗi chấm lấy ít nhất $3$. Bản vẽ thứ hai ở Hình 3 có tám chấm, vậy số tám đạt được. 2. Không. Nối hai người đã chơi cùng nhau. Khi ấy có năm chấm bậc lẻ, mà năm là số lẻ. 3. Có. Bỏ thẻ đầu tiên thì còn $2,2,1,1$. Đó là bước 2 của báo cáo miền bắc, và từ đó mọi việc êm xuôi.
:::

## Ghi chú lịch sử

**Mỗi cầu được đếm hai lần.** Bổ đề này có từ bài viết đầu tiên về những cây cầu ở Königsberg. Leonhard Euler ghi số cầu bên cạnh mỗi vùng đất và nhận thấy các số ấy cộng lại bằng hai lần số cầu. Ông cũng nêu lý do: một cây cầu nối hai vùng, nên mỗi vùng đếm nó một lần. Ngay mục sau ông rút ra rằng số vùng có số cầu lẻ phải là số chẵn. Ông cần điều đó để biết chuyến đi nào có thể có. Những bàn tay và bữa tiệc thì về sau mới bước vào câu chuyện.

*Nguồn: Leonhard Euler, "Solution of a problem in the geometry of position", bản tiếng Anh của Michael Behrend, cantab.net, Maze texts, mục 16 và 17, đọc ngày 31 tháng 12 năm 2026.*

**Hai người, một phương pháp.** Năm 1955, Václav Havel công bố phương pháp lấy số lớn nhất trước, viết bằng tiếng Séc, trong một tạp chí ở Praha. Bài dài bốn trang, nhan đề nghĩa là "Một nhận xét về sự tồn tại của các đồ thị hữu hạn". S. L. Hakimi tìm ra cùng quy tắc ấy và công bố năm 1962, bằng tiếng Anh, trong một tạp chí toán ứng dụng. Ngày nay phương pháp mang tên cả hai người.

*Nguồn: Thư viện Toán học số Séc, dml.cz, mục 108220, và Eric W. Weisstein, "Graphic Sequence", MathWorld, cùng đọc ngày 31 tháng 12 năm 2026.*
