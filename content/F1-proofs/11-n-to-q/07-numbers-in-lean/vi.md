---
title: Người thư ký đã biết từ lâu
form: 2
quote: "Một người hỏi vật này làm bằng gì. Người kia chỉ đáp: không. Tôi đứng nhầm hàng rồi."
by: "Một ông khách đến khiếu nại hóa đơn tiền ga"
---

Dưới song sắt của ô cửa nhỏ, chỉ có giấy mới lọt qua. Vì thế, sáng Chủ nhật, bà đốc công phải để chiếc hộp rỗng và chiếc xe goòng lại bên ngoài. Bà đứng vào hàng, mỗi vành tai giắt một cây bút chì, tay cắp bản thiết kế của cả một tuần. Cô bé Alice, Oliver và Giáo sư Abel đứng sau bà. Sau song sắt là người thư ký, đeo đôi ống tay áo màu xám. Ông đọc những gì người ta luồn vào, rồi nói "được" hoặc "không".

Hai người này chưa gặp nhau bao giờ. Bà thì vật gì chưa rõ làm bằng gì, bà chưa cho vào bãi đất. Ông thì điều gì chưa chứng minh trên giấy, ông chưa tin. Oliver đoán hai người sẽ mến nhau.

Bà luồn bản thiết kế đầu tiên qua song sắt. *Có một ngôi nhà đầu tiên, và nhà nào cũng có một nhà kế tiếp.* "Không," người thư ký nói. Hình vẽ kèm theo, ông còn chưa nhìn tới.

Ở đây "không" có thể mang hai nghĩa: tờ giấy viết sai, hoặc tờ giấy không viết bằng thứ tiếng của ông. Lần này là nghĩa nào?

![Hình 1. Hàng người trước ô cửa nhỏ. Bà đốc công có hai cây bút chì. Người thư ký sau song sắt có hai từ.](figs/01-vi.svg)

## Con phố trong hai dòng

Hóa ra là do thứ tiếng. Người thư ký là một chương trình máy tính, và chương trình ấy tên là Lean. Giáo sư Abel biết tiếng của Lean, nên ông giúp Alice viết lại bản thiết kế. Lần này người thư ký nói "được".

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat
  deriving Repr
```

`MyNat` chỉ là một cái tên, viết tắt của "số tự nhiên của tôi" trong tiếng Anh. Dấu hai chấm đọc là "là một trong các": `n : MyNat` nói rằng `n` là một trong các số này. Hai dòng có vạch đứng ở đầu là hai cách để có một số như thế. Dòng thứ nhất nói: `zero`, tức là số $0$, là một số. Dòng thứ hai nói: nếu đã có một số, ta gọi là `n`, thì `succ n` cũng là một số. Đó là "cái kế tiếp" của hôm thứ Hai, và `succ` viết tắt cho *successor*, tiếng Anh nghĩa là "số liền sau". Dòng cuối chỉ nhờ Lean in các số này ra khi có người muốn xem.

Vậy mỗi số mang theo một tờ biên lai ghi rõ số ấy được làm ra thế nào. Biên lai của số $2$ là `succ (succ zero)`: cái kế tiếp của cái kế tiếp của cái đầu tiên.

![Hình 2. Hai dòng ấy làm việc. Mỗi số mang theo tờ biên lai của mình.](figs/02-vi.svg)

Oliver chưa yên tâm. Hôm thứ Hai, chính hai câu ấy nằm trên tờ giấy của cậu, và vì chúng mà Euclid phải đi lòng vòng. Phải có ba quy tắc mới chặn được những con phố hỏng. Cậu đã chép ba quy tắc ra ba tờ giấy nữa, và định luồn tiếp vào sau tờ đầu. *Người thư ký còn cần mấy tờ trong ba tờ ấy? Bạn hãy đoán trước khi đọc tiếp.*

Ông không cần tờ nào. Khác biệt nằm ở từ đầu tiên. `inductive` hứa nhiều hơn tờ giấy của Oliver: ngoài những số do hai dòng này làm ra thì không có số nào khác, và hai biên lai khác nhau luôn là hai số khác nhau. Có lời hứa ấy rồi thì chứng minh được cả ba quy tắc, và Lean đã có sẵn các chứng minh.

| Quy tắc của hôm thứ Hai | Con phố bị quy tắc ấy cấm | Vì sao biên lai cũng cấm |
|---|---|---|
| Hai nhà khác nhau không bao giờ có chung nhà kế tiếp | phố thòng lọng, nơi `succ zero` trùng với `succ` của nhà số $3$ | hai biên lai khác nhau |
| Nhà số $0$ không là nhà kế tiếp của nhà nào | phố vòng tròn, nơi `zero` là `succ` của nhà số $2$ | một biên lai mở đầu bằng `zero`, biên lai kia bằng `succ` |
| Điều gì đúng với $0$, và nhà nào cũng truyền sang nhà kế tiếp, thì đúng với mọi nhà | dãy nhà phía sau | ở đó không nhà nào có biên lai kết thúc ở `zero` |

Bà đốc công đọc từ `inductive` hai lần rồi chép vào sổ. Từ ấy đỡ cho bà được nửa trang giấy.

## Đi qua mọi ngọn đèn

Bây giờ họ muốn nhờ kiểm tra dãy đèn thứ nhất của hôm thứ Ba: $0+n=n$ với mọi $n$. Muốn vậy thì người thư ký phải có cả phép cộng nữa.

Oliver nhìn đồng hồ. Cậu bảo máy thì nhanh thật, nhưng các số không có tận cùng, mà nếu người thư ký thử lần lượt từng số thì đến Giáng sinh họ vẫn còn đứng đây.

Người thư ký không thử số nào cả. Ông nhận được tờ này:

```lean
def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]
```

Ba dòng đầu là phép cộng. Các mũi tên nói rằng `add` nhận hai số và cho ra một số, còn `add m n` là cách viết của $m+n$. Hai dòng tiếp theo chính là hai dòng của hôm thứ Ba: $m+0=m$, và $m+s(n)=s(m+n)$. Dòng thứ hai này còn có một cái tên trong cuốn cẩm nang, là `add_succ`.

Sau đó là chứng minh. Dòng đầu của chứng minh có tên của khẳng định, rồi "với mọi `n`", rồi đến khẳng định, và từ `by` báo rằng tiếp theo là các bước chứng minh. `induction n with` dựng dãy đèn lên. Phải chỉ ra hai điều, mỗi điều có một dòng.

- Dòng `zero` là ngọn đèn của $0$. Từ `rfl` nghĩa là: cứ tính cả hai vế, hai vế ra như nhau. Quả thật $0+0$ là $0$, theo dòng thứ nhất của phép cộng.
- Dòng `succ k ih` là bước truyền. Giả sử ngọn đèn của một số `k` nào đó đang cháy. Đó là giả thiết quy nạp. Ở đây nó được đặt tên là `ih`, và nội dung là $0+k=k$. Bây giờ phải thắp ngọn đèn của số kế tiếp, `succ k`.

Từ ngắn `rw` nghĩa là "viết lại". Thấy vế trái của một đẳng thức ở đâu thì thay bằng vế phải. Khẳng định dành cho `succ k` biến đổi như sau:

| Đã dùng | Còn phải chứng minh | Viết theo hôm thứ Ba |
|---|---|---|
| chưa dùng gì | `add zero (succ k) = succ k` | $0+s(k)=s(k)$ |
| `add_succ` | `succ (add zero k) = succ k` | $s(0+k)=s(k)$ |
| `ih` | `succ k = succ k` | $s(k)=s(k)$ |

Ở hàng cuối, hai vế giống hệt nhau, và không còn việc gì phải làm. "Được," người thư ký nói.

![Hình 3. Bước truyền cho một số k bất kỳ. Thay hai lần ở vế trái, và hai vế như nhau.](figs/03-vi.svg)

Alice đặt tờ giấy hôm thứ Ba của cô xuống bên cạnh. Trên đó ghi $0+s(n)=s(0+n)=s(n)$, đúng hai lần thay ấy, theo đúng thứ tự ấy. Người thư ký chỉ kiểm tra ngọn đèn của $0$ và một bước truyền có chữ cái. Việc này nhanh như hắt hơi một cái, mà dùng được cho mọi số.

## Một tấm vé vào ngăn kéo

Rồi người thư ký kéo ra một ngăn kéo. Trong đó có đủ các loại số của cả tuần qua, dùng được ngay, trong một thư viện mà rất nhiều người đã cùng viết cho Lean. Có số tự nhiên, món nợ, phân số, và tít bên trong còn có cả một sợi dây. Oliver ngồi phịch xuống sàn. Họ khuân hộp suốt một tuần, thế mà người thư ký đã biết tất cả từ lâu!

Bà đốc công thì chỉ hỏi những thứ trong ngăn kéo làm bằng gì. Alice thử với phân số trước.

```lean
#eval (1 : ℚ) / 3 + 1 / 6      -- 1 / 2
#eval ((6 : ℚ) / 8).num        -- 3
#eval ((6 : ℚ) / 8).den        -- 4
```

`#eval` nghĩa là "hãy tính và cho tôi xem kết quả". `ℚ` là ký hiệu của các phân số. Viết `(1 : ℚ)` là để nói rằng số $1$ này là một phân số, vì người thư ký còn biết cả số $1$ của con phố. Hai gạch ngang mở đầu một lời ghi chú cho người đọc, Lean không đọc phần ấy. Ở đây, ghi chú cho biết kết quả hiện ra. Đuôi `.num` hỏi tử số, đuôi `.den` hỏi mẫu số.

Họ đã đưa vào tấm vé "$6$ đồng cho $8$ trẻ em". Kết quả là $3$ và $4$. Hôm thứ Năm, một phân số là cả một lớp những tấm vé cùng giá: $\frac34$, $\frac68$, $\frac9{12}$ và tiếp nữa. Ngăn kéo thì mỗi lớp chỉ giữ một tấm vé, tấm đã tối giản. Mẫu số của tấm ấy lớn hơn $0$, và ngoài $1$ ra thì tử số và mẫu số không có ước chung nào. Cuốn cẩm nang chứng minh rằng mỗi lớp có đúng một tấm như vậy.

![Hình 4. Bên trái là cả một lớp tấm vé. Trong ngăn kéo, chỉ tấm đã tối giản đại diện cho cả lớp.](figs/04-vi.svg)

Làm thế có cái lợi. Muốn biết hai phân số có bằng nhau không, ta khỏi phải nhân chéo. Chỉ cần xem hai bên có cùng tử số và cùng mẫu số không. Và làm thế cũng phải trả giá. Cách cộng tốt của hôm thứ Năm cho

$$\frac13+\frac16=\frac{1\cdot6+1\cdot3}{3\cdot6}=\frac9{18},$$

mà $\frac9{18}$ thì không được nằm trong ngăn kéo. Sau mỗi phép cộng lại phải chia cả hai số cho ước chung lớn nhất của chúng, ở đây là $9$, rồi mới cất $\frac12$ vào được. Bà đốc công giữ cả lớp, nên chưa bao giờ phải làm việc này.

| Trong ngăn kéo | Làm bằng gì | Trên bãi đất |
|---|---|---|
| số tự nhiên | `zero` và `succ` | cũng hai dòng ấy |
| món nợ | một số tự nhiên $n$, hoặc một món nợ $n+1$, để số $0$ chỉ có một lần | một lớp trang sổ |
| phân số | một tấm vé đã tối giản | một lớp tấm vé |
| sợi dây | những lớp dãy số khép dần | đã đặt hôm thứ Bảy, chưa giao |

Vậy để dựng một số, không chỉ có một cách đúng. Vật liệu thì khác nhau, còn tính toán thì ra như nhau. Sợi dây mà thành phố mới chỉ đặt mua thì đã có sẵn trong ngăn kéo này. Nó được làm theo kiểu của xưởng thứ hai hôm thứ Bảy, từ những phân số càng lúc càng gần nhau. Khe hở cũng đã được kiểm tra ở ô cửa: cuốn cẩm nang có một chứng minh bằng Lean rằng không phân số nào là cận trên nhỏ nhất của đống ở chỗ kêu. Chứng minh ấy dài bằng cả cánh tay, và người thư ký đã nói "được".

## Một tiếng "được" đáng giá bao nhiêu

Oliver đâm ra bạo dạn. Cậu viết lại hai dòng của phép cộng theo trí nhớ rồi luồn vào. "Được," người thư ký nói. Oliver nhờ tính $3+2$, và nhận về $3$.

Cậu đã bỏ sót một từ. Dòng thứ hai của cậu nói rằng $m+s(n)$ là $m+n$, thiếu chữ $s$ đứng trước. Thế là bước thì đếm đủ, mà chân chẳng đi bước nào.

![Hình 5. Ba cộng hai theo hai quy tắc. Người thư ký nhận cả hai.](figs/05-vi.svg)

Sao người thư ký lại nói "được"? Điều người ta hỏi ông là: hai dòng này có cho mỗi cặp số một kết quả không? Có chứ. Chẳng ai hỏi ông đó có phải phép cộng của hôm thứ Ba không. Muốn hỏi điều đó thì phải viết ra một khẳng định, chẳng hạn $0+n=n$. Với quy tắc của Oliver, khẳng định ấy sai, vì bây giờ $0+1$ là $0$, nên không thể có chứng minh nào. Một tiếng "được" chỉ đáng giá bằng những gì ghi trên giấy, và phải có một người biết mình định viết gì đọc lại tờ giấy ấy.

::: {.verse}
**Thiếu một từ**

| Oliver chép hai dòng,
| Rơi đâu một chữ, cậu không hay gì.
| Ông xem từng nét bút chì,
| Dòng nào cũng ổn, tức thì gật ngay.
|
| Giờ xin ba cộng hai đây:
| Vẫn ba, hai bước đã bay đâu rồi?
| Ông xem tờ giấy mà thôi,
| Còn trong đầu cậu, có trời mới hay.
|
| Vậy nên trước lúc chìa tay,
| Ngồi xem từng chữ, chữ này nghĩa sao.
| Đúng như mình muốn chưa nào?
| Đúng rồi thì mới luồn vào xin ông.
:::

Đó là câu trả lời cho câu hỏi hôm thứ Bảy. Một người chẳng chịu tin trước điều gì đã nói "được" với con phố, với $0+n=n$ và với khe hở.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Tiếng "được" cho mọi n dựa trên hai dòng của phép cộng và trên quy nạp, và cả hai dựa trên tờ giấy đầu tiên.](figs/06-vi.svg)

Bà đốc công hài lòng. Bà rút cây bút chì bên tai trái, luồn qua song sắt làm quà. Cây bút đủ mảnh để lọt. "Không," người thư ký nói, rồi đẩy cây bút trả lại.

Trên đường ra, Oliver hí hoáy viết kín một mẩu giấy. Cậu lấy $1$ chia cho $7$, ghi dần từng chữ số, và đã viết tới mép giấy. $0{,}142857142857$, mà vẫn chưa thấy hết. Bà đốc công bảo ngày mai, thứ Hai, cái lán của bà mở cửa cho mọi người, mà trong đó giấy thì có cả khối. Các chữ số của một phân số có bao giờ chịu nghỉ không?

## Bí mật toán học

> **Kiểu quy nạp.** Hai dòng `zero` và `succ` tạo ra một kiểu mà các phần tử là đúng những thứ này: `zero`, `succ zero`, `succ (succ zero)` và tiếp nữa. Lấy `zero` làm $0$ và `succ` làm $s$, ta được một hệ Peano: Lean *chứng minh* được cả ba tiên đề từ định nghĩa.
>
> **Quy nạp trong Lean.** Để chứng minh $P(n)$ với mọi $n$, ta trao một chứng minh của $P(0)$, và một chứng minh của $P(s(k))$, trong đó được dùng $P(k)$ dưới tên `ih`.
>
> **Phân số trong thư viện.** Đó là một cặp $(a,b)$ gồm một số nguyên $a$, một số tự nhiên $b\ne0$, cùng các chứng minh rằng $b\ne0$ và rằng $a$ và $b$ không có ước chung nào lớn hơn $1$. Mỗi lớp những cặp có mẫu số khác $0$ chứa đúng một cặp như thế.

Cách đọc các ký hiệu: $P(n)$ là một câu nói về $n$, như ở Chương 2. $s(k)$ là số liền sau của $k$. Trong truyện này, có thể hiểu **kiểu** là tập hợp: `n : MyNat` đọc là "$n$ là một phần tử của `MyNat`".

**Những điều tạm tin.** Lean cũng là một chương trình, do con người viết ra. Một phần khá nhỏ của Lean, gọi là hạt nhân, là nơi kiểm tra mọi chứng minh lần cuối. Ai dựa vào một tiếng "được" là dựa vào phần ấy, và vào lời hứa đứng sau từ `inductive`. Hôm thứ Hai, ta đã tạm tin rằng có một con phố không có tận cùng. Ở ô cửa này vẫn là giả thiết ấy, nói bằng lời khác.

Số nguyên trong thư viện cũng không phải là một lớp các cặp. Có hai loại biên lai: một loại cho các số $0,1,2$ và tiếp nữa, một loại cho các món nợ, trong đó biên lai mang số $n$ chỉ số $-(n+1)$. Nhờ vậy số $0$ chỉ có một biên lai. Còn số thực ở đó là một lớp các dãy Cauchy, như trong truyện 11.6.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai dòng làm ra mọi số | Mỗi số một tờ biên lai | Có ba quy tắc nhờ chứng minh, không phải nhờ đòi hỏi |
| `induction` | Ngọn đèn của $0$ và một bước có chữ cái | Kiểm tra khẳng định về mọi số chỉ bằng hai việc |
| `rw` | Thay vế trái bằng vế phải | Theo dõi phép tính từng dòng một |
| Một tấm vé cho cả lớp | Đưa vào $6$ và $8$, nhận về $3$ và $4$ | Nhìn là biết hai phân số có bằng nhau không |
| Tiếng "được" đáng giá bao nhiêu | Phép cộng thiếu một từ | Tự đọc lại khẳng định |

## Thử nghĩ xem

1. Biên lai của số $4$ viết thế nào? Trong đó có mấy từ `succ`?
2. Ngăn kéo giữ hai số nào cho $\frac{10}{4}$, và hai số nào cho $\frac{10}{-4}$? Mẫu số phải lớn hơn $0$.
3. Oliver bỏ sót một từ ở dòng *thứ nhất*: với cậu, $m+0$ luôn là $0$, còn dòng thứ hai thì viết đúng, $m+s(n)=s(m+n)$. Bây giờ $3+2$ là bao nhiêu? Chứng minh $0+n=n$ bằng dãy đèn có còn qua cửa không?

::: {.answers}
**Lời giải.** 1. `succ (succ (succ (succ zero)))`, có bốn từ `succ`. 2. Với $\frac{10}4$, ngăn kéo giữ $5$ và $2$. Với $\frac{10}{-4}$ thì giữ $-5$ và $2$, vì dấu trừ phải chuyển lên tử số. 3. Bây giờ $3+0=0$, $3+1=s(0)=1$ và $3+2=s(1)=2$. Chứng minh vẫn qua cửa: $0+0=0$, và bước truyền vẫn như cũ. Vậy tiếng "được" này cũng không cho biết quy tắc ấy có phải là phép cộng của hôm thứ Ba không. Khẳng định $m+0=m$ thì sẽ làm lộ ra chỗ sai, vì $3+0$ là $0$.
:::

## Ghi chú lịch sử

**Đôi khi cũng có ích.** Từ rất lâu trước khi có những chương trình như thế, Alfred North Whitehead và Bertrand Russell đã viết toán học ra giấy, bắt đầu từ những bước logic đầu tiên. Bộ *Principia Mathematica* của hai ông ra mắt thành ba tập vào các năm 1910, 1912 và 1913. Người đọc phải kiên nhẫn. Mãi tới tập hai, định lý $1+1=2$ mới được chứng minh, vì trong bộ sách này các con số đến muộn, như một trường hợp riêng của những thứ tổng quát hơn. Hai tác giả ghi thêm: "Mệnh đề trên đôi khi cũng có ích. Nó được dùng ít nhất ba lần", rồi kể ra là ở những chỗ nào.

*Nguồn: B. Linsky, "The Notation in Principia Mathematica", và B. Linsky, A. D. Irvine, "Principia Mathematica", Stanford Encyclopedia of Philosophy.*
