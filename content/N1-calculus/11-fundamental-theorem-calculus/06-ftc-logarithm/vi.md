---
title: Thửa ruộng của người lái đò
form: 2
quote: "Phần của tôi dài nhất, và tôi yêu cầu được biết vì sao nó không phải phần lớn nhất."
by: "Người con út, nhờ ông giữ sổ nhắn hộ"
---

Ngăn kéo âm một trống không, chỉ có một tờ di chúc. Ông giữ sổ đã gọi thợ khóa đến, vì ông cần trang của $\frac1x$. Giờ thì ông cầm trong tay nguyện vọng cuối cùng của một người lái đò. "Tôi để lại cho ba đứa con," tờ giấy viết, "thửa ruộng nằm giữa con đường và bờ sông, chia làm ba phần bằng nhau. Đứa cả được từ 1 đến 2, đứa thứ từ 2 đến 4, đứa út từ 4 đến 8."

Ngay chiều hôm ấy cả ba người con đến. Họ đã nhiều năm không nói với nhau câu nào, nên từng người một đến bảo ông giữ sổ rằng chia thế là gian lận.

Ba phần có thể bằng nhau không, khi phần cuối dài gấp bốn phần đầu?

## Ngắn mà sâu, dài mà nông

Con đường chạy thẳng từ bến đò đi ra. Ta đo dọc theo con đường, lấy một trăm bước làm đơn vị. Tại chỗ $x$, thửa ruộng sâu $\frac1x$ của một trăm bước, tính từ đường xuống đến bờ sông. Vậy tại 1 ruộng sâu 100 bước, tại 2 sâu 50 bước, còn tại 8 chỉ sâu mười hai bước rưỡi.

![Hình 1. Thửa ruộng nằm giữa con đường và bờ sông. Trong ba phần, phần sau dài gấp đôi phần trước.](figs/01-vi.svg)

Vì sao trong ngăn kéo không có trang nào thì ta đã biết. Quy tắc cho lũy thừa bảo rằng trang của $x^n$ là $\frac{x^{n+1}}{n+1}$, mà với $n=-1$ thì phải chia cho 0. Nhưng thiếu công thức chưa phải là thiếu trang. Theo truyện 11.2, chừng nào $x$ còn lớn hơn 0 thì $\frac1x$ liên tục, và phần đất từ 1 đến $x$ có độ dốc đúng bằng $\frac1x$. Chính phần đất ấy *là* trang ta tìm. Ta gọi nó là

$$\ell(x)=\int_1^x\frac{dt}t$$

và tên của hàm số này là **logarit tự nhiên**. Nếu ở trường bạn đã gặp logarit như phép ngược của lũy thừa thì đây chính là hàm số ấy. Điều này ta tạm tin cho đến Chương 16. Còn mọi điều nói sau đây đều lấy từ chính thửa ruộng.

Vậy tờ di chúc nói rằng $\ell(2)$, $\ell(4)-\ell(2)$ và $\ell(8)-\ell(4)$ là cùng một số.

| Người con | Từ, đến | Chiều dài | Độ sâu ở đầu | Độ sâu ở cuối |
|---|---|---:|---:|---:|
| Con cả | 1 đến 2 | 1 | $1$ | $\frac12$ |
| Con thứ | 2 đến 4 | 2 | $\frac12$ | $\frac14$ |
| Con út | 4 đến 8 | 4 | $\frac14$ | $\frac18$ |

Người con cả có phần ngắn nhất nên thấy mình bị thiệt. Người con út có phần nông nhất nên cũng thấy mình bị thiệt. Oliver dò mắt theo từng cột. "Mỗi lần chiều dài gấp đôi thì độ sâu còn một nửa," cậu nói. "Vậy là vẫn thế."

Người con cả nhờ ông giữ sổ nói lại rằng với hình chữ nhật thì có thể đúng. Nhưng bờ sông thì cong.

## Mỗi phần mười dải

Vậy ta cắt mỗi phần thành mười dải rộng bằng nhau. Dải đầu của người con cả đi từ 1 đến 1,1. Dải đầu của người con thứ đi từ 2 đến 2,2, còn người con út bắt đầu bằng dải từ 4 đến 4,4. Mỗi dải của người con thứ dài gấp đôi dải mang cùng số của người con cả. Và ở đó ruộng chỉ sâu bằng một nửa, vì $\frac1{2x}$ là một nửa của $\frac1x$.

Giờ ta đặt ván vào trong từng dải và phủ vải lên trên, như ở truyện 11.3. Mỗi tấm ván của người con thứ dài gấp đôi và sâu bằng nửa tấm ván tương ứng của người con cả, nên diện tích bằng nhau. Với vải cũng thế, và với người con út cũng thế. Cả ba được cùng những tổng này:

| Số dải của mỗi phần | Ván, cho cả ba | Vải, cho cả ba |
|---|---:|---:|
| 10 | 0,669 | 0,719 |
| 100 | 0,691 | 0,696 |
| 1000 | 0,6929 | 0,6934 |

![Hình 2. Bốn tấm ván dưới phần từ 1 đến 2 và bốn tấm dưới phần từ 2 đến 4. Hai tấm ván mang cùng một số thì có diện tích bằng nhau.](figs/02-vi.svg)

Cắt thành bao nhiêu dải thì cũng vậy. Ván và vải khép dần về một số, và với cả ba người con đó là cùng một số. Oliver nói đúng, bờ sông cong hay thẳng cũng mặc. Mỗi người được khoảng 0,693 của một hình vuông cạnh một trăm bước, tức là 6930 bước vuông.

Truyện trước cho cùng câu trả lời ấy chỉ trong một dòng. Lấy một đồng hồ chạy nhanh gấp đôi, $t=2s$. Khi đó $\frac{dt}t$ thành $\frac{2\,ds}{2s}=\frac{ds}s$, hai số 2 triệt tiêu nhau. Lúc $s$ đi từ 1 đến 2 thì $t$ đi từ 2 đến 4.

::: {.verse}
**Tờ di chúc**

| Phần anh ngắn, ruộng lại sâu,
| Phần em nông choẹt, đi lâu mới cùng.
| Ván đem lót, vải đem trùm,
| Ba phần đo lại vẫn chung một lời.
| Chiều dài gấp đúng đôi rồi,
| Chiều sâu còn nửa, vậy thời vẫn cân.
:::

## Nhân thành cộng

Số 2 ở đây chẳng có gì đặc biệt. Nếu ta kéo dài thửa ruộng từ 1 đến $b$ ra $a$ lần thì nó nằm từ $a$ đến $ab$. Độ sâu của nó bị chia cho $a$, còn diện tích giữ nguyên. Vậy ta có thể đi đến $ab$ theo hai chặng, chặng đầu đến $a$, chặng sau qua thửa ruộng đã kéo dài:

$$\ell(ab)=\ell(a)+\ell(b)$$

Lấy $6=2\cdot3$. Từ 1 đến 2 có 0,693. Từ 2 đến 6 là thửa ruộng từ 1 đến 3 được kéo dài gấp đôi, và nó có 1,099. Cộng lại là 1,792.

![Hình 3. Phần đất từ 1 đến 6, chia làm hai. Phần từ 2 đến 6 là phần đất từ 1 đến 3, dài gấp đôi và sâu bằng nửa.](figs/03-vi.svg)

| Tích | Đất đến số thứ nhất | Đất đến số thứ hai | Tổng | Đất đến tích |
|---|---:|---:|---:|---:|
| $2\cdot3=6$ | 0,693 | 1,099 | 1,792 | 1,792 |
| $2\cdot4=8$ | 0,693 | 1,386 | 2,079 | 2,079 |
| $3\cdot4=12$ | 1,099 | 1,386 | 2,485 | 2,485 |

Trang này có ích là ở chỗ ấy. Ai có một bảng dài những số như thế thì nhân được bằng cách cộng: tra hai số, cộng lại, rồi tìm tổng trong bảng. Chỉ có một chỗ để tìm thấy, vì đi thêm bước nào là đất tăng thêm bước ấy.

Ở bên dưới số 1 thì ta đi ngược lại, và đất được tính với dấu trừ. Từ 1 về $\frac12$ ta được $-0{,}693$. Như thế là khớp: $2\cdot\frac12=1$, tổng bằng 0, mà từ 1 đến 1 thì không có đất.

## Bao xa thì được mười?

Người con thứ muốn có thêm đất. Sau chỗ 8 thửa ruộng vẫn còn, tuy mỗi lúc một nông. Alice hỏi phải đi bao xa thì từ 1 đến đó có 10 đơn vị, còn Oliver ngờ rằng cả thửa ruộng gom lại cũng không được chừng ấy.

Cứ đi xa gấp đôi thì lại được thêm 0,693. Sau 14 lần gấp đôi ta có 9,70, sau 15 lần có 10,40. Vậy là tới được, nhưng chỗ ấy cách bến $2^{15}=32\,768$ trăm bước. Nếu một bước dài 70 xăng-ti-mét thì ở đó ruộng vẫn còn sâu hai mi-li-mét. Muốn có 100 đơn vị thì phải gấp đôi 145 lần. Đất vượt qua mọi con số, chỉ là nó không vội.

Không phải thửa ruộng nào nông dần cũng thế. Với $\frac1{x^2}$, một trang là $-\frac1x$, và phần đất từ 1 đến $x$ là $1-\frac1x$. Đi xa đến đâu thì số này vẫn nhỏ hơn 1. Vậy thấy ruộng nông dần thì chưa đủ. Còn phải hỏi nó nông đi nhanh đến mức nào.

![Hình 4. Phần đất từ 1 đến x của hai thửa ruộng. Với một phần x, nó đi qua 1 tại chỗ e rồi cứ tăng mãi. Với một phần x bình phương, nó không bao giờ tới 1.](figs/04-vi.svg)

Thế thửa ruộng của người lái đò có đúng 1 đơn vị ở chỗ nào? Đến 2 thì mới có 0,693, còn thiếu. Đến 3 thì có 1,099, đã thừa. Phần đất có độ dốc ở mọi chỗ nên liên tục, và theo định lý giá trị trung gian ở Chương 5, đâu đó ở giữa nó nhận giá trị 1. Nó chỉ nhận một lần, vì nó luôn tăng. Chỗ ấy gọi là $e$, và bằng khoảng 2,718. Ta đã gặp một con số mang tên ấy ở truyện 3.2, bên âu nước có tính lãi. Hai số ấy là một, điều này ta cũng tạm tin cho đến Chương 16.

Về phía bến đò, thửa ruộng cũng không có điểm dừng, nhưng là theo chiều sâu. Từ 1 về $\frac12$ có 0,693 đơn vị, từ $\frac12$ về $\frac14$ lại có chừng ấy, cứ thế sau mỗi lần chia đôi. Vậy phần đất giữa 0 và 1 không có diện tích, và không trang nào của $\frac1x$ đi qua được số 0. Người lái đò biết vì sao di chúc của mình bắt đầu từ 1.

![Hình 5. Đi về phía bến đò. Mỗi phần dài bằng nửa và sâu gấp đôi phần bên phải nó, và phần nào cũng có 0,693 đơn vị.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Phần đất từ 1 đến x có hai tính chất. Một tính chất cho độ dốc của nó. Tính chất kia biến nhân thành cộng, và từ đó suy ra đất không có điểm dừng. Hai điều gộp lại cho mỗi diện tích đúng một chỗ.](figs/06-vi.svg)

Người con cả nhờ ông giữ sổ nhắn với người con út rằng các phép tính đều đúng. Người con út nhờ ông gửi lời cảm ơn. Lúc ấy người con thứ nói trống không rằng ở chỗ 4 có một cây lê. Cây mọc đúng trên đường ranh. Vậy lê là của ai? Cả ba cùng lên tiếng một lúc, nói rất to và nói với nhau, lần đầu tiên sau nhiều năm.

Ông giữ sổ cất tờ di chúc lại vào ngăn kéo âm một rồi dán lên đó một cái nhãn: "Một phần $x$. Không có công thức, nhưng có ruộng."

Bây giờ ngăn nào cũng có trang của mình. Thứ bảy là ngày tổng vệ sinh mà ông đã định trước, nên ông rút hết các ngăn kéo ra, đổ mọi trang thành một đống để lau gỗ cho sạch. Lau xong rồi thì làm sao biết trang nào đi với trang nào?

## Bí mật toán học

> **Phần đất dưới một phần x.** Với $x>0$, đặt $\displaystyle\ell(x)=\int_1^x\frac{dt}t$. Khi đó $\ell$ khả vi và $\ell'(x)=\frac1x$. Với mọi $a,b>0$ ta có $\ell(ab)=\ell(a)+\ell(b)$. Hàm số $\ell$ luôn tăng, và nhận mỗi số thực đúng một lần.

Cách đọc các ký hiệu: $\frac{dt}t$ là cách viết gọn của $\frac1t\,dt$. Với $x$ nhỏ hơn 1, tích phân đi ngược, và $\ell(x)$ là số âm. Chỗ mà $\ell$ nhận giá trị 1 gọi là $e$.

Vì sao điều này đúng: $\frac1t$ liên tục khi $t>0$, nên phần thứ nhất của định lý cơ bản cho ta độ dốc. Phần đất từ 1 đến $ab$ gồm phần đất từ 1 đến $a$ và phần đất từ $a$ đến $ab$. Trong phần thứ hai ta đặt $t=as$. Nó trở thành $\int_1^b\frac{ds}s$, tức là $\ell(b)$. Độ dốc ở đâu cũng lớn hơn 0, nên theo Chương 8 thì $\ell$ tăng. Từ $\ell(ab)=\ell(a)+\ell(b)$ ta có $\ell(2^n)=n\,\ell(2)$ và $\ell\bigl(\frac1{2^n}\bigr)=-n\,\ell(2)$. Vậy $\ell$ vượt lên trên mọi số và xuống dưới mọi số, và theo định lý giá trị trung gian, nó không bỏ sót số nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trang của $\frac1x$ chính là phần đất | Ngăn kéo trống và tờ di chúc | Có nguyên hàm mà không cần công thức |
| Dài gấp đôi, sâu bằng nửa | Ba người con với ba phần bằng nhau | Thấy diện tích bằng nhau mà không cần cộng |
| Nhân thành cộng | Đi đến 6 qua ngả 2 | Nhân bằng cách cộng |
| Không có điểm dừng, nhưng chậm | Mười lăm lần gấp đôi để có 10 | Không tin một thửa ruộng chỉ vì nó nông dần |
| Diện tích 1 tại $e$ | Đến 2 còn thiếu, đến 3 đã thừa | Biết $e$ nằm ở đâu |

## Thử nghĩ xem

1. Phần đất từ 1 đến 5 là 1,609. Phần đất từ 1 đến 10, từ 1 đến 25 và từ 1 đến $\frac15$ là bao nhiêu?
2. Một người con thứ tư xuất hiện và được thửa ruộng từ 3 đến 12. Thế có công bằng không?
3. Cho $x$ lớn hơn 1. Hãy đặt một tấm ván duy nhất và phủ một tấm vải duy nhất từ 1 đến $x$. Bạn biết được gì về $\ell(x)$?

::: {.answers}
**Lời giải.** 1. $10=2\cdot5$, nên được $0{,}693+1{,}609=2{,}302$. (Lấy nhiều chữ số hơn thì là 2,303.) $25=5\cdot5$ cho $1{,}609+1{,}609=3{,}218$. Còn với $\frac15$ ta được $-1{,}609$. 2. Không. Thửa ruộng từ 3 đến 12 là thửa ruộng từ 1 đến 4 kéo dài gấp ba. Nó có $\ell(4)=1{,}386$, bằng hai phần của hai người khác cộng lại. Phần này còn chồng lên phần của họ. 3. Ván dài $x-1$ và sâu $\frac1x$, còn vải sâu 1. Vậy $1-\frac1x\le\ell(x)\le x-1$.
:::

## Ghi chú lịch sử

**Thương bằng nhau, đất bằng nhau.** Grégoire de Saint-Vincent là một tu sĩ dòng Tên người Bruges. Cuốn *Opus geometricum* năm 1647 của ông dày hơn 1250 trang. Trong đó ông chỉ ra rằng với đường cong $y=\frac1x$, phần đất trên $[a,b]$ bằng phần đất trên $[c,d]$ nếu $\frac ab=\frac cd$. Ông không viết rằng chuyện này dính đến logarit. Người nối hai điều ấy lại là học trò của ông, Alphonse Antonio de Sarasa. Nhiều người tìm đọc cuốn sách chủ yếu vì một chỗ sai: nó còn tuyên bố cầu phương được hình tròn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gregorius Saint-Vincent", MacTutor History of Mathematics, Đại học St Andrews.*

**Chỗ mà không ai đặt tên.** Năm 1661, Christiaan Huygens nghiên cứu phần đất dưới $y=\frac1x$ và quan hệ của nó với logarit. Cũng năm ấy ông tính logarit cơ số 10 của $e$ đến 17 chữ số thập phân. Nhưng với ông đó là một hằng số trong phép tính, và ông không nói rằng đằng sau nó có một con số. Đó chính là con số $e$: phần đất từ 1 đến $e$ có diện tích 1.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor History of Mathematics, Đại học St Andrews.*
