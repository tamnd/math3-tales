---
title: Kho đá sau giờ làm
form: 2
quote: "Ai đong trúng thì được lấy nước. Ai làm ngập sân thì được lấy cây lau nhà."
by: "Tấm biển treo trên máy bơm"
---

Bức tường mới đã xây xong, và bác thợ đá đang ngắm nó từ cửa sổ quán ăn bên kia đường. Cửa kho để ngỏ. Trên bàn có sáu chiếc bình, một cái kéo, một tờ giấy và năm cái cốc chưa ai rửa. Con lừa đứng ở cửa nhìn vào. Ai ghé qua cũng được thử.

## Phòng thí nghiệm

### 1. Cho xin một lít

Chậu đang cạn và chứa được $60$ lít. Có ba cặp bình: $4$ và $7$ lít, $6$ và $10$ lít, $9$ và $14$ lít. Không bình nào có vạch. Bạn được đổ một bình đầy vào chậu, hoặc múc một bình đầy từ chậu ra. Mỗi lần như thế tính là một bước.

::: {.play #two-jugs}
![](figs/01-vi.svg)

**Với những cặp bình nào thì đong được đúng một lít trong chậu?** Hãy nói to điều bạn đoán trước khi đổ bình đầu tiên. Sau đó mới thử, càng ít bước càng tốt.

Làm trên giấy thì như sau. Chọn một cặp và viết số $0$. Mỗi bước, bạn cộng thêm một trong hai số, hoặc bớt đi một trong hai số. Không được xuống dưới $0$, cũng không được vượt quá $60$. Bạn có tới được số $1$ không? Vẽ một trục số từ $0$ đến $60$, đi qua số nào thì chấm một chấm ở số ấy, rồi nhìn các chấm.
:::

Kết quả ở ngay dưới đây. Đoán xong hãy đọc.

| Cặp bình | Ước chung lớn nhất | Lượng nhỏ nhất | Cách đong |
|---|---:|---:|---|
| $4$ và $7$ | $1$ | $1$ lít | $4+4-7$, ba bước |
| $6$ và $10$ | $2$ | $2$ lít | $6+6-10$, ba bước |
| $9$ và $14$ | $1$ | $1$ lít | $14+14-9-9-9$, năm bước |

Cặp ở giữa trông hiền lành, vậy mà chính cặp ấy không bao giờ cho một lít. $2$ chia hết $6$ và chia hết $10$, nên theo truyện 8.2, $2$ chia hết mọi lượng nước trong chậu. Mà $2$ không chia hết $1$. Mọi chấm của bạn đều rơi vào số chẵn. Cặp $9$ và $14$ thì to hơn, trông cũng khó chịu hơn, nhưng ước chung lớn nhất của hai số ấy là $1$. Theo truyện 8.5, thế là đủ.

### 2. Tờ giấy cắt thành hình vuông

Bạn cần một tờ giấy A4, một cây thước kẻ và một cái kéo. Cắt tờ giấy cho còn dài $27$ xentimét, rộng $21$ xentimét. Bây giờ cắt ra hình vuông lớn nhất có thể. Còn lại một dải giấy. Từ dải ấy lại cắt ra hình vuông lớn nhất, cắt được mấy cái thì cắt, rồi làm như thế với dải tiếp theo. Hình vuông cuối cùng sẽ lớn chừng nào? Hãy đoán một số trước rồi mới cắt.

![Hình 1. Nhát cắt đầu tiên. Phần còn lại là việc của bạn.](figs/02-vi.svg)

Bảng dưới đây ghi đủ các nhát cắt. Cắt xong nhát cuối hãy đọc tiếp.

| Tờ giấy hoặc dải giấy | Các hình vuông cắt ra | Còn lại |
|---|---|---|
| $27$ nhân $21$ | $1$ hình, cạnh $21$ | $21$ nhân $6$ |
| $21$ nhân $6$ | $3$ hình, cạnh $6$ | $6$ nhân $3$ |
| $6$ nhân $3$ | $2$ hình, cạnh $3$ | không còn gì |

Đó chính là những phép chia của truyện 8.4: $27=1\cdot21+6$, $21=3\cdot6+3$ và $6=2\cdot3+0$. Hình vuông cuối cùng có cạnh $\gcd(27,21)=3$. Ghép các hình vuông lại như cũ, bạn sẽ thấy cả lượt đi lên. Hình vuông nhỏ vừa dải giấy cuối, nên vừa hình vuông cạnh $6$, nên vừa hình vuông cạnh $21$, và vừa cả tờ giấy. Lấy $9\cdot7=63$ hình vuông nhỏ là phủ kín được tờ giấy, không hở chỗ nào.

![Hình 2. Tờ giấy 27 nhân 21, cắt đến hết. Hình vuông cuối cùng vừa mọi hình vuông khác.](figs/03-vi.svg)

Bây giờ lấy một tờ A4 nguyên, vừa rút trong tập giấy ra. Tờ giấy dài $297$ milimét, rộng $210$ milimét. Cắt được một hình vuông cạnh $210$, rồi hai hình cạnh $87$, hai hình cạnh $36$, hai hình cạnh $15$, hai hình cạnh $6$ và hai hình cạnh $3$. Sao lúc nào cũng là hai? Khổ A4 được làm sao cho nửa tờ có hình dạng gần như y hệt cả tờ. Câu đố cuối cùng cho thấy chuyện ấy dính dáng gì đến những số hai này.

### 3. Năm cái cốc tập đếm

Bạn chỉ cần năm cái cốc. Xếp chúng thành một hàng, cái nào cũng úp. Cốc ngửa thì tính là $16$, $8$, $4$, $2$ hoặc $1$, kể từ trái sang phải, còn cốc úp thì tính là $0$. Vậy cả hàng đang ghi số $0$.

Muốn đếm thêm một, hãy lật cốc ngoài cùng bên phải. Lật xong mà cốc ngửa thì dừng. Lật xong mà cốc úp thì sang cốc kế bên trái và làm y như thế. Hãy thử đếm đến $5$. Rồi đoán xem: năm cái cốc đếm được đến bao nhiêu? Và tới lúc ấy bạn đã phải lật cốc bao nhiêu lần? Hãy ghi lại cả hai điều bạn đoán rồi mới đọc phần dưới hình.

![Hình 3. Một bước đếm, từ 11 sang 12. Phải lật ba cái cốc.](figs/04-vi.svg)

Hàng cốc đếm được đến $16+8+4+2+1=31$. Còn số lần lật thì hãy xét riêng từng cốc. Cốc ngoài cùng bên phải bước nào cũng bị lật, cốc kế bên thì hai bước một lần, cốc tiếp theo bốn bước một lần.

| Cốc tính là | $1$ | $2$ | $4$ | $8$ | $16$ |
|---|---:|---:|---:|---:|---:|
| Số lần lật khi đếm đến $31$ | $31$ | $15$ | $7$ | $3$ | $1$ |

Cộng lại là $57$ lần, chưa đến hai lần cho mỗi bước. Phần lớn các bước đều ngắn, chỉ có bước từ $15$ sang $16$ là phải lật cả năm cốc. Quy tắc này chính là cách gói của truyện 8.6. Khi cốc ngoài cùng đã ngửa sẵn, thêm một vạch rời nữa là đủ một gói hai vạch. Chỗ của vạch rời thành ra trống, còn gói mới thì chuyển sang chỗ bên trái. Đến số $31$, cốc nào cũng ngửa. Thêm một bước là cả năm cốc bị lật, và hàng cốc lại ghi số $0$. Muốn ghi số $32$ thì phải có cái cốc thứ sáu.

## Câu đố

Mấy câu đầu dễ thôi. Đến hai câu cuối thì nên kiếm cái ghế mà ngồi.

1. Hai ngọn đèn vừa nháy cùng lúc. Một ngọn cứ $12$ giây nháy một lần, ngọn kia cứ $18$ giây nháy một lần. Bao lâu nữa chúng lại nháy cùng lúc?
2. Bạn có bình $9$ lít và bình $15$ lít. Trong ba lượng $3$, $4$ và $6$ lít, lượng nào đong được?
3. Hai số liền nhau $n$ và $n+1$ có thể có những ước chung nào? Còn $n$ và $n+2$ thì sao?
4. Hôm nay là thứ tư. Cách đây $1000$ ngày là thứ mấy?
5. Trong cơ số nào thì số hai trăm được viết là $242$?
6. Các chữ số của $7215$ cộng lại được $15$. Hãy chứng minh rằng một số và tổng các chữ số của số ấy luôn có cùng số dư khi chia cho $9$. Nếu đếm theo tá thì số nào giữ vai trò của số $9$? Thử lại với $200=(148)_{12}$.
7. Với hai bình $9$ và $14$ lít, cách đong của Alice là $2\cdot14-3\cdot9=1$, còn của Oliver là $11\cdot9-7\cdot14=1$. Cả hai đều đúng. Đi từ cách này sang cách kia thế nào, và còn những cách khác không?
8. Trên cân đĩa có một cái bao, nặng một số nguyên ki-lô-gam, nhiều nhất là $13$. Bạn có ba viên đá nặng $1$, $3$ và $9$ ki-lô-gam, được đặt lên cả hai đĩa, kể cả bên cạnh cái bao. Có phải lúc nào cũng tìm ra cái bao nặng bao nhiêu không?
9. Một tờ giấy có hai cạnh $1$ và $\sqrt2$. Ở đây $\sqrt2$ là số dương có bình phương bằng $2$, khoảng $1{,}414$. Cắt ra một hình vuông cạnh $1$. Hãy chứng minh rằng từ dải giấy còn lại cắt được hai hình vuông, và dải mới đồng dạng với dải cũ, tức là có cùng hình dạng, chỉ khác cỡ. Từ đó suy ra điều gì về $\sqrt2$?

::: {.answers}
**Lời giải.**

1. Sau $36$ giây. Ngọn thứ nhất nháy sau $12,24,36$ giây, ngọn thứ hai sau $18,36$ giây. Số đầu tiên có trong cả hai dãy chính là bội chung nhỏ nhất của truyện 8.5.
2. $6=15-9$ và $3=9+9-15$. Không đong được $4$, vì $3$ chia hết $9$ và $15$ nhưng không chia hết $4$.
3. Ước chung nào cũng chia hết hiệu. Với $n$ và $n+1$, hiệu là $1$, nên chỉ còn $1$ và $-1$. Với $n$ và $n+2$, hiệu là $2$. Nếu $n$ chẵn thì $2$ chia hết cả hai, và ước chung lớn nhất là $2$. Nếu $n$ lẻ thì ước chung lớn nhất là $1$.
4. Thứ năm. $-1000=(-143)\cdot7+1$. $143$ tuần là $1001$ ngày, lùi như thế là quá một ngày, nên phải tiến lại một ngày. Từ thứ tư tiến một ngày là thứ năm.
5. Cơ số $9$. Cứ thử: trong cơ số $8$, số ấy là $2\cdot64+4\cdot8+2=162$, còn nhỏ, trong cơ số $9$ thì là $2\cdot81+4\cdot9+2=200$. Cơ số lớn hơn thì được số lớn hơn. Cũng có thể tính. Từ $2b^2+4b+2=200$ suy ra $b^2+2b+1=100$, mà vế trái là $(b+1)^2$. Vậy $b+1=10$.
6. $10-1$, $100-1$, $1000-1$ và những số tiếp theo là $9$, $99$, $999$, đều là bội của $9$. Lấy một số trừ đi tổng các chữ số của số ấy: chữ số $d$ ở hàng trăm để lại $99d$, và các chữ số khác cũng tương tự. Vậy hiệu là $9m$ với một số nguyên $m$. Nếu số ban đầu là $9q+r$ thì tổng các chữ số là $9q+r-9m=9(q-m)+r$, nên số dư vẫn là $r$. Đếm theo tá thì đó là số $11$, vì $12-1$, $144-1$ và các số tiếp theo đều là bội của $11$. Với $200$, tổng là $1+4+8=13$, và $200-13=187=17\cdot11$.
7. Lấy cách của Alice, thêm $14$ bình $9$ lít và bớt $9$ bình $14$ lít, ta được cách của Oliver: $-3+14=11$ và $2-9=-7$. Làm như vậy là thêm $14\cdot9$ rồi bớt $9\cdot14$, nên lượng nước vẫn như cũ. Có thể làm thêm bao nhiêu lần cũng được, theo cả hai chiều, nên có vô số cách.
8. Có. Mỗi viên đá hoặc nằm ở đĩa đối diện cái bao, hoặc nằm cạnh cái bao, hoặc ở trên bàn, nên được tính là cộng, trừ, hoặc không tính. Riêng viên $1$ cho các số $-1,0,1$. Viên $3$ dời cả đoạn ba số này xuống hoặc lên $3$ đơn vị. Ba đoạn là $-4,-3,-2$, rồi $-1,0,1$, rồi $2,3,4$, gộp lại là mọi số từ $-4$ đến $4$. Viên $9$ dời cả đoạn chín số này đi $9$ đơn vị. Các đoạn chạy từ $-13$ đến $-5$, từ $-4$ đến $4$ và từ $5$ đến $13$, vẫn không sót số nào. Chẳng hạn $5=9-3-1$: viên $9$ ở một bên, viên $3$ và viên $1$ nằm cạnh cái bao. Bao nặng $14$ thì chịu, vì $1+3+9=13$.
9. Dải giấy có hai cạnh $1$ và $s=\sqrt2-1$. Cắt hai hình vuông cạnh $s$ thì còn $1-2s=3-2\sqrt2$. Mà $s\cdot s=2-2\sqrt2+1$ cũng là số ấy. Dải mới có hai cạnh $s$ và $s\cdot s$, dải cũ có hai cạnh $1$ và $s$, vậy cả hai cạnh đều nhỏ đi theo cùng tỉ lệ $s$, và hai dải đồng dạng. Do đó lần nào cũng cắt được hai hình vuông, và không bao giờ dừng.

   Với tờ giấy có hai cạnh là số nguyên thì việc cắt bao giờ cũng dừng. Giả sử $\sqrt2$ là một phân số $p/q$. Tờ giấy có hai cạnh $q$ và $p$ sẽ đồng dạng với tờ của ta, nên cắt mãi không dừng, trong khi hai cạnh lại là số nguyên. Điều đó không thể xảy ra. Vậy $\sqrt2$ không phải là phân số.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Chứng minh về số nguyên được dùng những gì? | Các Điều trên bảng, và việc không có số nguyên nào nằm giữa $0$ và $1$ | Nhân với số âm thì bất đẳng thức đảo chiều |
| $a$ có vừa $b$ không? | $a\mid b$ nghĩa là $b=a\cdot k$, và khi đó $a$ cũng vừa các tổng và hiệu | Từ $a\mid b\cdot c$ không suy ra được $a$ vừa một trong hai số |
| Nếu không vừa thì sao? | $a=qb+r$ với $0\le r<b$, theo đúng một cách | Ở phía dưới $0$, số dư vẫn không âm |
| Thước chung dài nhất là bao nhiêu? | Thay số lớn bằng số dư, cho đến khi số dư bằng $0$ | $\gcd(0,0)=0$ là do quy ước |
| Từ $a$ và $b$ đong được những gì? | Các bội của $\gcd(a,b)$, và không gì khác | Một lượng có thể có nhiều cách đong |
| Viết một số lớn thế nào? | Chia cho cơ số, rồi viết các số dư từ phải sang trái | Chưa biết cơ số thì các chữ số chưa nói lên điều gì |

::: {.verse}
**Cây thước sau cùng**

| Đo xong thấy mẩu dôi ra,
| Đem đo lại thước, xem đà vừa chưa.
| Đến khi chẳng mẩu nào thừa,
| Thước sau cùng sẽ đo vừa cả hai.
|
| Hai bình, một chậu chung tay,
| Đong ra mọi bội thước này, chẳng sai.
| Lượng không là bội, đừng nài,
| Chỉ thêm ướt áo, ướt hài, ướt chân.
:::

## Cánh cửa tiếp theo

Bác thợ đá về kho và muốn dọn đống thước cũ. Bác định cưa thành thước ngắn cho lũ trẻ trong làng. Bác ra điều kiện hẳn hoi: mỗi cây phải cưa thành những khúc bằng nhau, và mỗi khúc dài một số nguyên đốt. Khúc dài một đốt thì không tính, bác gọi đó là mùn cưa.

Alice vạch dấu, Oliver cưa. Thước số 12 cho hai bạn tha hồ chọn: hai khúc $6$ đốt, ba khúc $4$ đốt, bốn khúc $3$ đốt hoặc sáu khúc $2$ đốt. Thước số 9 chỉ có một cách, là ba khúc $3$ đốt. Đến thước số 13, Alice thử chia hai, chia ba, chia bốn, chia năm, chia sáu. Lần nào cũng còn dư, mà chia nhiều hơn sáu thì khúc nào cũng ngắn hơn hai đốt.

![Hình 4. Các thước số 2 đến số 13. Những cây màu cam vẫn còn nguyên.](figs/05-vi.svg)

Đến tối, vài cây thước vẫn còn nguyên, và Oliver treo chúng lên một cái đinh riêng: $2,3,5,7,11,13$. Cậu nhìn dãy số ấy hồi lâu. Các khoảng cách là $1,2,2,4,2$, trông chẳng ra quy luật gì. Rồi cậu để ý thấy một chuyện khác. Khúc nào cưa rồi mà còn cưa được thì cưa tiếp, cho đến khi không khúc nào cưa được nữa. Lúc đó, trên sàn chỉ còn những khúc dài đúng bằng các cây thước trên đinh. Những cây thước ấy là loại gì mà cưa mãi không đứt, còn mọi cây khác thì đều do chúng ghép thành?
